"""Phase 5: turn mainline history between T0 and end into change events.

One mainline (first-parent) commit = one candidate event, diffed against its first parent.
On kubernetes/website that is one merged PR. Every walked commit ends up in exactly one of:
events.jsonl (2..N in-scope files), events_single.jsonl (1 file), rejected_commits.jsonl.
"""

from __future__ import annotations

import difflib
import re
import subprocess
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from . import mdtext
from .corpus import scope_reason
from .parse import load_i18n, parse_document

PR_RE = re.compile(r"^Merge pull request #(\d+) from ([^/\s]+)/")
_LINK_URL_RE = re.compile(r"\]\([^)]*\)")
_HREF_RE = re.compile(r"""href\s*=\s*["'][^"']*["']""", re.I)


# ------------------------------------------------------------------ git access

class BlobReader:
    """Long-lived `git cat-file --batch` reading blobs by object id."""

    def __init__(self, repo: Path):
        self.p = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.cache: dict[str, str] = {}

    def get(self, oid: str) -> str | None:
        if oid in self.cache:
            return self.cache[oid]
        self.p.stdin.write(oid.encode() + b"\n")
        self.p.stdin.flush()
        header = self.p.stdout.readline().split()
        if header[-1] == b"missing":
            return None
        size = int(header[2])
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)
        text = data.decode("utf-8", "replace").replace("\r\n", "\n")
        if len(self.cache) > 4000:
            self.cache.clear()
        self.cache[oid] = text
        return text

    def close(self):
        self.p.stdin.close()
        self.p.wait()


@dataclass
class FileChange:
    status: str          # A M D R (T treated as M)
    old_path: str | None
    new_path: str | None
    old_oid: str | None
    new_oid: str | None
    similarity: int | None = None
    added: int = 0
    deleted: int = 0


@dataclass
class Commit:
    sha: str
    parents: list[str]
    date: str
    author: str
    subject: str
    body: str
    changes: list[FileChange] = field(default_factory=list)

    @property
    def title(self) -> str:
        m = PR_RE.match(self.subject)
        if m:
            first = next((ln.strip() for ln in self.body.splitlines() if ln.strip()), "")
            return first or self.subject
        return self.subject

    @property
    def pr_number(self) -> int | None:
        m = PR_RE.match(self.subject)
        return int(m.group(1)) if m else None

    @property
    def pr_author(self) -> str:
        m = PR_RE.match(self.subject)
        return m.group(2) if m else self.author


ZERO = "0" * 40


def walk(repo: Path, t0: str, end: str) -> list[Commit]:
    fmt = "%x1e%H%x1f%P%x1f%cI%x1f%an%x1f%s%x1f%b%x1f"
    out = subprocess.run(
        ["git", "-C", str(repo), "-c", "core.quotepath=off", "log", f"{t0}..{end}", "--first-parent",
         "--diff-merges=first-parent", "--raw", "--numstat", "--no-abbrev", "-M", "--reverse", f"--format={fmt}"],
        capture_output=True, check=True).stdout.decode("utf-8", "replace")
    commits = []
    for rec in out.split("\x1e")[1:]:
        sha, parents, date, author, subject, body, rest = rec.split("\x1f", 6)
        c = Commit(sha, parents.split(), date, author, subject, body)
        nums = []
        for line in rest.splitlines():
            if line.startswith(":"):
                meta, *paths = line.split("\t")
                _, _, old_oid, new_oid, st = meta[1:].split()
                kind = st[0] if st[0] != "T" else "M"
                if kind == "R":
                    fc = FileChange("R", paths[0], paths[1], old_oid, new_oid, int(st[1:] or 0))
                elif kind == "C":
                    fc = FileChange("A", None, paths[1], None, new_oid)
                elif kind == "A":
                    fc = FileChange("A", None, paths[0], None, new_oid)
                elif kind == "D":
                    fc = FileChange("D", paths[0], None, old_oid, None)
                else:
                    fc = FileChange("M", paths[0], paths[0], old_oid, new_oid)
                c.changes.append(fc)
            elif line.strip() and line[0].isdigit() or line.startswith("-\t"):
                a, d, *_ = line.split("\t")
                nums.append((0 if a == "-" else int(a), 0 if d == "-" else int(d)))
        for fc, (a, d) in zip(c.changes, nums):
            fc.added, fc.deleted = a, d
        commits.append(c)
    return commits


# ------------------------------------------------------------------ diffing parsed documents

def strip_link_urls(text: str) -> str:
    return _HREF_RE.sub('href=""', _LINK_URL_RE.sub("]()", text))


def token_change(old: str, new: str, enc) -> int:
    """Inserted + deleted tokens, from a line diff refined by a token diff on changed hunks."""
    a, b = old.split("\n"), new.split("\n")
    n = 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        ta = enc.encode("\n".join(a[i1:i2]), disallowed_special=())
        tb = enc.encode("\n".join(b[j1:j2]), disallowed_special=())
        sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
        same = sum(blk.size for blk in sm.get_matching_blocks())
        n += (len(ta) - same) + (len(tb) - same)
    return n


def match_units(old_units: list[dict], new_units: list[dict], old_doc: str, new_doc: str) -> dict:
    """Pair old and new units (non-document) of one file.

    Identical content is paired first (so inserting a paragraph does not mark every later one
    as changed even though its ordinal id shifts), then remaining units are paired by id.
    """
    def key(uid: str, doc: str) -> str:
        return uid[len(doc):]

    olds = [u for u in old_units if u["unit_type"] != "document"]
    news = [u for u in new_units if u["unit_type"] != "document"]
    by_hash: dict[tuple, list] = defaultdict(list)
    for u in olds:
        by_hash[(u["unit_type"], u["content_hash"])].append(u)
    paired_old, paired_new = set(), set()
    for u in news:
        lst = by_hash.get((u["unit_type"], u["content_hash"]))
        if lst:
            o = lst.pop(0)
            paired_old.add(o["unit_id"])
            paired_new.add(u["unit_id"])
    rem_old = {key(u["unit_id"], old_doc): u for u in olds if u["unit_id"] not in paired_old}
    modified_old, modified_new, added, deleted = [], [], [], []
    for u in news:
        if u["unit_id"] in paired_new:
            continue
        o = rem_old.pop(key(u["unit_id"], new_doc), None)
        if o is not None and o["unit_type"] == u["unit_type"]:
            modified_old.append(o["unit_id"])
            modified_new.append(u["unit_id"])
        else:
            if o is not None:
                deleted.append(o["unit_id"])
            added.append(u["unit_id"])
    deleted += [u["unit_id"] for u in rem_old.values()]
    return {"modified_old": modified_old, "modified_new": modified_new, "added": added, "deleted": deleted}


# ------------------------------------------------------------------ per-commit analysis

@dataclass
class FileDiff:
    change: FileChange
    old_doc: dict | None
    new_doc: dict | None
    old_units: list[dict]
    new_units: list[dict]
    old_text: str | None
    new_text: str | None
    units: dict
    changed_tokens: int
    body_same: bool
    same_without_links: bool


class Analyzer:
    def __init__(self, cfg, enc):
        self.cfg = cfg
        self.enc = enc
        self.repo = cfg.raw_dir("k8s")
        self.blobs = BlobReader(self.repo)
        # one i18n table (T0) for every snapshot, so UI-string edits never look like content changes
        self.i18n = load_i18n(self.repo, cfg["sources"]["k8s"]["t0_sha"])
        self.root = cfg["explore"]["docs_root"]

    def in_scope(self, path: str | None, text: str | None) -> bool:
        if not path or not path.startswith(self.root) or not path.endswith(".md"):
            return False
        fm = mdtext.split_front_matter(text)[0] if text else {}
        return scope_reason(path, fm, self.cfg) is None

    def file_diff(self, c: Commit, fc: FileChange) -> FileDiff | None:
        old_text = self.blobs.get(fc.old_oid) if fc.old_oid and fc.old_oid != ZERO else None
        new_text = self.blobs.get(fc.new_oid) if fc.new_oid and fc.new_oid != ZERO else None
        old_in = self.in_scope(fc.old_path, old_text)
        new_in = self.in_scope(fc.new_path, new_text)
        if not old_in and not new_in:
            return None
        # a file moving into or out of scope counts as added or deleted for the corpus
        if not old_in:
            old_text = None
        if not new_in:
            new_text = None
        parent = c.parents[0] if c.parents else ""
        od, ou = (parse_document(fc.old_path, old_text, parent, self.enc, self.i18n) if old_text is not None
                  else (None, []))
        nd, nu = (parse_document(fc.new_path, new_text, c.sha, self.enc, self.i18n) if new_text is not None
                  else (None, []))
        units = match_units(ou, nu, fc.old_path or "", fc.new_path or "")
        old_body = ou[0]["text"] if ou else ""
        new_body = nu[0]["text"] if nu else ""
        return FileDiff(fc, od, nd, ou, nu, old_text, new_text, units,
                        token_change(old_body, new_body, self.enc),
                        old_body == new_body and old_text is not None and new_text is not None,
                        strip_link_urls(old_body) == strip_link_urls(new_body))


# ------------------------------------------------------------------ filters

def revert_targets(commits: list[Commit]) -> tuple[set[str], set[int], set[str]]:
    """(shas that are reverts, PR numbers that were reverted, titles that were reverted)."""
    is_revert, prs, titles = set(), set(), set()
    for c in commits:
        t = c.title
        if re.match(r"(?i)^revert", t):
            is_revert.add(c.sha)
            text = t + "\n" + c.body
            prs.update(int(x) for x in re.findall(r"(?:#|PR\s*|pull request\s*)(\d{4,6})", text, re.I))
            titles.update(m.strip() for m in re.findall(r'"(.+)"', t))
    return is_revert, prs, titles


def classify(c: Commit, diffs: list[FileDiff], cfg, reverts) -> tuple[list[str], list[str]]:
    """Return (failed_rules, passed_rules), in the fixed rule order."""
    f = cfg["filters"]
    bots = [b.lower() for b in cfg["explore"]["bot_author_patterns"]]
    is_revert, rev_prs, rev_titles = reverts
    content = [d for d in diffs if not d.body_same or d.old_text is None or d.new_text is None]
    rules = [
        ("merge", not c.changes),
        ("bot", any(b in c.pr_author.lower() for b in bots)),
        ("out_of_scope", not diffs),
        ("rename_only", bool(diffs) and all(d.change.status == "R" and d.body_same for d in diffs)),
        ("format_only", bool(diffs) and not content and not all(d.change.status == "R" for d in diffs)),
        ("link_only", bool(content) and all(d.old_text is not None and d.new_text is not None
                                            and d.same_without_links for d in content)),
        ("trivial", bool(content) and sum(d.changed_tokens for d in content) < f["trivial_min_tokens"]),
        ("bulk", len(content) > f["bulk_max_files"]),
        ("revert", c.sha in is_revert or (c.pr_number in rev_prs) or (c.title in rev_titles)),
        ("delete_only", bool(content) and all(d.new_text is None for d in content)),
    ]
    failed = [name for name, hit in rules if hit]
    passed = [name for name, hit in rules if not hit]
    return failed, passed


# ------------------------------------------------------------------ event records

def _utc(iso: str) -> str:
    from datetime import datetime, timezone
    return datetime.fromisoformat(iso).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _insert_points(d: FileDiff) -> list[str]:
    """Parent-side sections into which new units were inserted (where the impact landed)."""
    old_ids = {u["unit_id"] for u in d.old_units}
    new_map = {u["unit_id"]: u for u in d.new_units}
    out = []
    for uid in d.units["added"]:
        p = new_map[uid].get("parent_id")
        if p is None:
            continue
        old_p = (d.change.old_path or "") + p[len(d.change.new_path or ""):]
        if old_p in old_ids and old_p not in out:
            out.append(old_p)
    return out


def make_event(c: Commit, trigger: FileDiff, others: list[FileDiff], n: int, passed: list[str],
               unchanged: bool) -> dict:
    impact_docs, impact_units, new_docs, per_doc = [], [], [], {}
    for d in sorted(others, key=lambda d: d.change.new_path or d.change.old_path):
        if d.old_text is None:
            new_docs.append(d.change.new_path)
            continue
        ins = _insert_points(d)
        units = d.units["modified_old"] + d.units["deleted"] + [u for u in ins if u not in d.units["modified_old"]]
        impact_docs.append(d.change.old_path)
        impact_units.extend(units)
        per_doc[d.change.old_path] = {"modified": d.units["modified_old"], "deleted": d.units["deleted"],
                                      "insert_points": ins, "status": d.change.status,
                                      "changed_tokens": d.changed_tokens}
    tc = trigger.change
    return {
        "event_id": f"k8s-{c.sha}-{n}",
        "source": "git",
        "commit_sha": c.sha,
        "parent_sha": c.parents[0],
        "timestamp": _utc(c.date),
        "declared_type": "new_knowledge" if trigger.old_text is None else "existing_knowledge_update",
        "trigger": {
            "doc_id": tc.new_path,
            "new_content": trigger.new_text,
            "changed_unit_ids": trigger.units["modified_new"] + trigger.units["added"],
            "old_doc_id": tc.old_path if trigger.old_text is not None else None,
            "status": tc.status if trigger.old_text is not None else "A",
            "deleted_unit_ids": trigger.units["deleted"],
            "changed_tokens": trigger.changed_tokens,
        },
        "gold_impact": {"doc_ids": impact_docs, "unit_ids": impact_units, "quality": "silver",
                        "new_doc_ids": new_docs, "per_doc": per_doc},
        "commit_meta": {
            "n_files_changed": 1 + len(others),
            "lines_added": trigger.change.added + sum(d.change.added for d in others),
            "lines_deleted": trigger.change.deleted + sum(d.change.deleted for d in others),
            "message": c.title,
            "pr_number": c.pr_number,
            "pr_author": c.pr_author,
            "n_files_changed_all": len(c.changes),
        },
        "filters_passed": passed,
        "unchanged_since_t0": unchanged,
    }


def pick_trigger(diffs: list[FileDiff]) -> FileDiff:
    cands = [d for d in diffs if d.new_text is not None]
    return sorted(cands, key=lambda d: (-d.changed_tokens, d.change.new_path))[0]


def run(cfg) -> dict:
    import tiktoken

    from .parse import write_jsonl

    src = cfg["sources"]["k8s"]
    enc = tiktoken.get_encoding(cfg["tokenizer"]["encoding"])
    an = Analyzer(cfg, enc)
    commits = walk(an.repo, src["t0_sha"], src["end_sha"])
    reverts = revert_targets(commits)
    lo, hi = 2, cfg["filters"]["bulk_max_files"]
    root = an.root

    events, single, rotated, rejected, renames = [], [], [], [], []
    touched: set[str] = set()   # paths changed in any way between T0 and the current parent
    for c in commits:
        docs_changes = [fc for fc in c.changes
                        if any(p and p.startswith(root) and p.endswith(".md") for p in (fc.old_path, fc.new_path))]
        for fc in docs_changes:
            if fc.status == "R":
                renames.append({"commit_sha": c.sha, "timestamp": _utc(c.date), "old_doc_id": fc.old_path,
                                "new_doc_id": fc.new_path, "similarity": fc.similarity})
        diffs = [d for d in (an.file_diff(c, fc) for fc in docs_changes) if d is not None]
        failed, passed = classify(c, diffs, cfg, reverts)
        content = [d for d in diffs if not d.body_same or d.old_text is None or d.new_text is None]
        if failed:
            rejected.append({"commit_sha": c.sha, "timestamp": _utc(c.date), "rule": failed[0],
                             "all_failed_rules": failed, "message": c.title, "pr_number": c.pr_number,
                             "n_scope_files": len(diffs), "n_content_files": len(content),
                             "changed_tokens": sum(d.changed_tokens for d in content)})
        else:
            trig = pick_trigger(content)
            others = [d for d in content if d is not trig]
            involved = {d.change.old_path for d in content if d.old_text is not None}
            unchanged = not (involved & touched) and all(d.change.status != "R" for d in content)
            ev = make_event(c, trig, others, 0, passed, unchanged)
            if len(content) == 1:
                single.append(ev)
            else:
                assert lo <= len(content) <= hi
                events.append(ev)
                for k, t in enumerate(sorted((d for d in content if d.new_text is not None),
                                             key=lambda d: d.change.new_path), 1):
                    rotated.append(make_event(c, t, [d for d in content if d is not t], k, passed, unchanged))
        for fc in c.changes:
            for p in (fc.old_path, fc.new_path):
                if p:
                    touched.add(p)
    an.blobs.close()

    from .annotation import reapply
    events = reapply(cfg, events)  # keep human labels from imported review batches

    out = cfg.path("processed") / "k8s"
    write_jsonl(out / "events.jsonl", events)
    write_jsonl(out / "events_single.jsonl", single)
    write_jsonl(out / "events_rotated.jsonl", rotated)
    write_jsonl(out / "renames.jsonl", renames)
    write_jsonl(cfg.path("interim") / "rejected_commits.jsonl", rejected)
    from .events_report import write_events_report
    chk = write_events_report(cfg, commits, events, single, rotated, rejected, renames)
    return {"walked": len(commits), "events": len(events), "events_single": len(single),
            "events_rotated": len(rotated), "rejected": len(rejected), "renames": len(renames),
            "check_failures": chk}
