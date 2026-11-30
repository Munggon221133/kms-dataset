"""Phase 6: blind human review of silver impact sets, and import of the answers.

Reviewers see, for each (trigger, document) pair, the commit title, the trigger's change, and the
document as it was *before* the commit. They are not told which documents were really edited in
the commit (gold candidates) and which are decoys (linked to the trigger but not edited).
Showing the edit of the real impact documents would reveal which ones are decoys, so it is not shown.
"""

from __future__ import annotations

import csv
import difflib
import hashlib
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

from . import mdtext
from .corpus import load_corpus, ls_tree, read_blobs
from .links import GLOSSARY_DIR, Resolver, build_url_index, load_redirects, static_doc_prefixes
from .graph import extract_links, reference_defs

ANSWERS = ("yes", "no", "unsure")


def _read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]


# ------------------------------------------------------------------ sampling

def size_bucket(n: int) -> str:
    return "1" if n == 1 else "2" if n == 2 else "3-4" if n <= 4 else "5+"


def stratified_sample(events: list[dict], k: int, seed: int, root: str) -> list[dict]:
    """Proportional allocation over (impact size bucket, trigger top folder), largest remainder,
    at least one event per non-empty stratum."""
    strata = defaultdict(list)
    for e in events:
        key = (size_bucket(len(e["gold_impact"]["doc_ids"])), e["trigger"]["doc_id"][len(root):].split("/", 1)[0])
        strata[key].append(e)
    total = sum(len(v) for v in strata.values())
    alloc = {s: max(1, int(k * len(v) / total)) for s, v in strata.items()}
    rem = sorted(strata, key=lambda s: (-(k * len(strata[s]) / total - int(k * len(strata[s]) / total)), s))
    i = 0
    while sum(alloc.values()) < k and i < 10 * len(rem):
        s = rem[i % len(rem)]
        if alloc[s] < len(strata[s]):
            alloc[s] += 1
        i += 1
    while sum(alloc.values()) > k:  # minimum-one rule can overshoot; trim largest strata
        s = max(alloc, key=lambda s: (alloc[s], s))
        alloc[s] -= 1
    rng = random.Random(seed)
    out = []
    for s in sorted(strata):
        pool = sorted(strata[s], key=lambda e: e["event_id"])
        rng.shuffle(pool)
        out.extend(pool[:min(alloc[s], len(pool))])
    return sorted(out, key=lambda e: e["timestamp"])


# ------------------------------------------------------------------ decoys

class LinkIndex:
    """Document-level link pairs (in scope) at a given SHA, cached."""

    def __init__(self, cfg):
        self.cfg = cfg
        self.repo = cfg.raw_dir("k8s")
        self.cache: dict[str, tuple[dict, set]] = {}

    def at(self, sha: str) -> tuple[dict[str, str], set[tuple[str, str]]]:
        if sha in self.cache:
            return self.cache[sha]
        root = self.cfg["explore"]["docs_root"]
        included, _ = load_corpus(self.cfg, sha)
        all_md = [p for p in ls_tree(self.repo, sha, root) if p.endswith(".md")]
        texts = read_blobs(self.repo, sha, all_md)
        fms = {p: mdtext.split_front_matter(t)[0] for p, t in texts.items()}
        url_idx, _ = build_url_index(fms)
        glossary = {p[len(GLOSSARY_DIR):-3].lower(): p for p in all_md if p.startswith(GLOSSARY_DIR)}
        res = Resolver(url_idx, load_redirects(self.repo, sha), static_doc_prefixes(self.repo, sha), glossary)
        pairs = set()
        for d, t in included.items():
            body = mdtext.split_front_matter(t)[1]
            for ln in extract_links(body, reference_defs(body)):
                tgt, _m = res.resolve(ln["kind"], ln["href"], d)
                if tgt and tgt != d and tgt in included:
                    pairs.add((d, tgt))
        self.cache = {sha: (included, pairs)}  # keep one snapshot in memory
        return included, pairs


def pick_decoys(e: dict, links: LinkIndex, n: int, seed: int) -> tuple[list[str], int]:
    included, pairs = links.at(e["parent_sha"])
    trig = e["trigger"]["old_doc_id"] or e["trigger"]["doc_id"]
    changed = set(e["gold_impact"]["doc_ids"]) | set(e["gold_impact"]["new_doc_ids"]) | {trig, e["trigger"]["doc_id"]}
    cands = sorted({b for a, b in pairs if a == trig} | {a for a, b in pairs if b == trig})
    cands = [c for c in cands if c not in changed and c in included]
    rng = random.Random(f"{seed}:{e['event_id']}")
    rng.shuffle(cands)
    return sorted(cands[:n]), len(cands)


# ------------------------------------------------------------------ review files

def fenced(text: str, lang: str) -> str:
    """Code fence longer than any backtick run inside, so embedded ``` blocks do not break it."""
    import re
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{lang}\n{text}\n{fence}"


def _diff(old: str, new: str) -> str:
    return "\n".join(difflib.unified_diff(old.split("\n"), new.split("\n"), "before", "after", n=3, lineterm=""))


def item_id(event_id: str, doc_id: str) -> str:
    return hashlib.sha256(f"{event_id}|{doc_id}".encode()).hexdigest()[:10]


def reviewed_event_ids(cfg, batches: list[str]) -> set[str]:
    """Event ids already in the given annotation batches (from their items.jsonl)."""
    out: set[str] = set()
    for b in batches:
        p = cfg.path("annotation") / b / "items.jsonl"
        if not p.exists():
            raise FileNotFoundError(f"cannot exclude {b}: {p} not found")
        out |= {it["event_id"] for it in _read(p)}
    return out


def build_batch(cfg, batch: str = "batch_01", force: bool = False, n_events: int | None = None,
                exclude_batches: list[str] | None = None) -> dict:
    """Sample events (stratified), add decoys, write blind review files.

    n_events defaults to annotation.n_events. Events already in exclude_batches are never sampled, so a
    later batch (e.g. batch_03) adds new events instead of repeating reviewed ones. The sampling seed
    includes the batch name when anything is excluded, so batch_01 keeps its original sample.
    """
    import tiktoken

    from .parse import load_i18n, parse_document

    a = cfg["annotation"]
    root = cfg["explore"]["docs_root"]
    out_dir = cfg.path("annotation") / batch
    key_dir = cfg.path("annotation") / f"{batch}_key"
    if (out_dir / "events").exists() and any((out_dir / "events").iterdir()) and not force:
        raise FileExistsError(f"{out_dir} already holds review files (and maybe answers); use --force to overwrite")
    skip = reviewed_event_ids(cfg, exclude_batches or [])
    (out_dir / "events").mkdir(parents=True, exist_ok=True)
    key_dir.mkdir(parents=True, exist_ok=True)

    events = [e for e in _read(cfg.path("processed") / "k8s" / "events.jsonl")
              if e["gold_impact"]["doc_ids"] and e["event_id"] not in skip]
    seed = f"{cfg.seed}:{batch}" if skip else cfg.seed
    sample = stratified_sample(events, n_events or a["n_events"], seed, root)
    enc = tiktoken.get_encoding(cfg["tokenizer"]["encoding"])
    i18n = load_i18n(cfg.raw_dir("k8s"), cfg["sources"]["k8s"]["t0_sha"])
    links = LinkIndex(cfg)
    repo = cfg.raw_dir("k8s")

    items, key, decoy_short = [], [], 0
    decoys = {}
    for e in sorted(sample, key=lambda e: (e["parent_sha"], e["event_id"])):  # keeps the link cache warm
        decoys[e["event_id"]], _n = pick_decoys(e, links, a["n_decoys"], cfg.seed)
        decoy_short += len(decoys[e["event_id"]]) < a["n_decoys"]

    for no, e in enumerate(sample, 1):
        trig_old_id = e["trigger"]["old_doc_id"]
        trig_new = parse_document(e["trigger"]["doc_id"], e["trigger"]["new_content"], e["commit_sha"], enc, i18n)[1][0]["text"]
        if trig_old_id:
            old_raw = read_blobs(repo, e["parent_sha"], [trig_old_id])[trig_old_id]
            trig_old = parse_document(trig_old_id, old_raw, e["parent_sha"], enc, i18n)[1][0]["text"]
            change = fenced(_diff(trig_old, trig_new), "diff")
        else:
            change = "New document:\n\n" + fenced(trig_new, "markdown")
        docs = [(d, "impact") for d in e["gold_impact"]["doc_ids"]] + [(d, "decoy") for d in decoys[e["event_id"]]]
        rng = random.Random(f"{cfg.seed}:order:{e['event_id']}")
        rng.shuffle(docs)
        texts = read_blobs(repo, e["parent_sha"], [d for d, _ in docs])
        L = [f"# Event {no:03d}\n",
             f"**Change title (PR):** {e['commit_meta']['message']}  ",
             f"**Date:** {e['timestamp'][:10]}  ",
             f"**Changed document (trigger):** `{e['trigger']['doc_id'][len(root):]}` "
             f"({'new document' if not trig_old_id else 'edited'})\n",
             "## What changed in the trigger\n", change, "",
             "## Documents to judge\n",
             "For each document below (shown as it was *before* the change), answer: "
             "**Does this document need to be changed because of the change in the trigger?** "
             "Write yes / no / unsure in your answer sheet, using the item id.\n"]
        for d, role in docs:
            iid = item_id(e["event_id"], d)
            text = parse_document(d, texts[d], e["parent_sha"], enc, i18n)[1][0]["text"]
            L += [f"### Item `{iid}` — `{d[len(root):]}`\n",
                  "<details><summary>Show document</summary>\n", fenced(text, "markdown"), "</details>\n"]
            items.append({"item_id": iid, "event_no": no, "event_id": e["event_id"], "doc_id": d})
            key.append({"item_id": iid, "event_id": e["event_id"], "doc_id": d, "role": role})
        (out_dir / "events" / f"{no:03d}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")

    with (out_dir / "answers_template.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "event_no", "doc_id", "answer", "note"])
        for it in items:
            w.writerow([it["item_id"], f"{it['event_no']:03d}", it["doc_id"][len(root):], "", ""])
    with (out_dir / "items.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    with (key_dir / "key.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for k in key:
            f.write(json.dumps(k, ensure_ascii=False) + "\n")

    roles = Counter(k["role"] for k in key)
    strata = Counter((size_bucket(len(e["gold_impact"]["doc_ids"])), e["trigger"]["doc_id"][len(root):].split("/", 1)[0])
                     for e in sample)
    return {"events": len(sample), "excluded_already_reviewed": len(skip), "items": len(items),
            "impact_items": roles["impact"],
            "decoy_items": roles["decoy"], "events_with_fewer_decoys": decoy_short,
            "strata": {f"{a}|{b}": v for (a, b), v in sorted(strata.items())}}


# ------------------------------------------------------------------ import

def cohen_kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if n == 0:
        return None
    cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[c] * cb[c] for c in cats) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def read_answers(path: Path) -> dict[str, str]:
    out = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            ans = (row.get("answer") or "").strip().lower()
            if ans:
                if ans not in ANSWERS:
                    raise ValueError(f"{path}: item {row['item_id']}: answer must be one of {ANSWERS}, got {ans!r}")
                out[row["item_id"]] = ans
    return out


def adjudicate(key: list[dict], answers: list[dict[str, str]]) -> list[dict]:
    """Per item: 'yes'/'no' when every annotator gave that answer, else 'disputed' (or 'unanswered')."""
    out = []
    for k in key:
        given = [a[k["item_id"]] for a in answers if k["item_id"] in a]
        if len(given) < len(answers):
            label = "unanswered"
        elif all(g == "yes" for g in given):
            label = "yes"
        elif all(g == "no" for g in given):
            label = "no"
        else:
            label = "disputed"
        out.append({**k, "answers": given, "label": label})
    return out


def apply_adjudication(events: list[dict], adjud: list[dict], kind: str = "human") -> list[dict]:
    """Set gold_impact.quality and per-document human labels on events that were reviewed.

    kind="llm" writes the same information to gold_impact.llm_labels / gold_impact.llm_quality
    and leaves `quality` alone: in the plan, `gold` means checked by a person.

    gold     = every impact document was judged 'yes' by all annotators
    rejected = every impact document was judged 'no' by all annotators
    otherwise the event stays 'silver' and keeps per-document labels in gold_impact.human_labels.
    """
    by_event = defaultdict(list)
    for r in adjud:
        if r["role"] == "impact":
            by_event[r["event_id"]].append(r)
    out = []
    for e in events:
        rs = by_event.get(e["event_id"])
        if rs:
            e = json.loads(json.dumps(e))
            labels = {r["doc_id"]: r["label"] for r in rs}
            vals = set(labels.values())
            q = "gold" if vals == {"yes"} else "rejected" if vals == {"no"} else "silver"
            if kind == "llm":
                e["gold_impact"]["llm_labels"] = labels
                e["gold_impact"]["llm_quality"] = q
            else:
                e["gold_impact"]["human_labels"] = labels
                e["gold_impact"]["quality"] = q
        out.append(e)
    return out


def import_batch(cfg, batch: str, answer_files: list[Path], kind: str = "human") -> dict:
    from .parse import write_jsonl

    key = _read(cfg.path("annotation") / f"{batch}_key" / "key.jsonl")
    answers = [read_answers(p) for p in answer_files]
    adjud = adjudicate(key, answers)
    suffix = "" if kind == "human" else f"_{kind}"
    write_jsonl(cfg.path("annotation") / f"{batch}_key" / f"adjudicated{suffix}.jsonl", adjud)

    res: dict = {"annotator_kind": kind, "annotators": len(answers), "items": len(key),
                 "answer_files": [str(p) for p in answer_files]}
    if len(answers) >= 2:
        common = [k["item_id"] for k in key if all(k["item_id"] in a for a in answers)]
        a0, a1 = [answers[0][i] for i in common], [answers[1][i] for i in common]
        res["kappa_3way"] = cohen_kappa(a0, a1)
        yn = [i for i in common if answers[0][i] != "unsure" and answers[1][i] != "unsure"]
        res["kappa_yes_no"] = cohen_kappa([answers[0][i] for i in yn], [answers[1][i] for i in yn])
        res["n_common"], res["n_yes_no"] = len(common), len(yn)
    for role in ("impact", "decoy"):
        lab = Counter(r["label"] for r in adjud if r["role"] == role)
        res[f"{role}_labels"] = dict(lab)
    dec = [r for r in adjud if r["role"] == "decoy" and r["label"] in ("yes", "no")]
    res["decoy_should_change_rate"] = (sum(r["label"] == "yes" for r in dec) / len(dec)) if dec else None
    imp = [r for r in adjud if r["role"] == "impact" and r["label"] in ("yes", "no")]
    res["impact_confirmed_rate"] = (sum(r["label"] == "yes" for r in imp) / len(imp)) if imp else None

    path = cfg.path("processed") / "k8s" / "events.jsonl"
    events = apply_adjudication(_read(path), adjud, kind)
    write_jsonl(path, events)
    qkey = "quality" if kind == "human" else "llm_quality"
    res["event_quality"] = dict(Counter(e["gold_impact"].get(qkey, "unreviewed") for e in events))
    (cfg.path("reports") / f"annotation_{batch}{suffix}.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    return res


def reapply(cfg, events: list[dict]) -> list[dict]:
    """Re-apply every adjudicated batch (used by `kmsdata events` so rebuilding keeps human labels)."""
    for p in sorted(cfg.path("annotation").glob("*_key/adjudicated.jsonl")):
        events = apply_adjudication(events, _read(p), "human")
    for p in sorted(cfg.path("annotation").glob("*_key/adjudicated_llm.jsonl")):
        events = apply_adjudication(events, _read(p), "llm")
    return events


def merge_reviewer(cfg, batch: str, reviewer: str) -> tuple[Path, dict]:
    """Merge one LLM reviewer's per-range CSVs into a single answer sheet, checked against items.jsonl.

    Rows are matched on item_id only (headings inside document text can look like item headings).
    Returns the merged path and a problem report: missing, unknown, duplicate and invalid rows.
    """
    root = cfg["explore"]["docs_root"]
    items = _read(cfg.path("annotation") / batch / "items.jsonl")
    known = {it["item_id"]: it for it in items}
    rows, seen, problems = {}, Counter(), {"missing": [], "unknown": [], "duplicate": [], "invalid": []}
    src_dir = cfg.path("annotation") / batch / "llm" / reviewer
    for p in sorted(src_dir.glob("events_*.csv")):
        with p.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                iid = (r.get("item_id") or "").strip().strip("`")
                seen[iid] += 1
                if iid not in known:
                    problems["unknown"].append(f"{p.name}:{iid}")
                    continue
                ans = (r.get("answer") or "").strip().lower()
                if ans not in ANSWERS:
                    problems["invalid"].append(f"{p.name}:{iid}:{ans}")
                    continue
                rows[iid] = {"answer": ans, "note": (r.get("note") or "").strip()}
    problems["duplicate"] = [k for k, v in seen.items() if v > 1 and k in known]
    problems["missing"] = [k for k in known if k not in rows]
    out = cfg.path("annotation") / batch / f"answers_llm_{reviewer}.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "event_no", "doc_id", "answer", "note"])
        for it in items:
            r = rows.get(it["item_id"], {"answer": "", "note": ""})
            w.writerow([it["item_id"], f"{it['event_no']:03d}", it["doc_id"][len(root):], r["answer"], r["note"]])
    return out, problems


# ------------------------------------------------------------------ human spot-check of LLM labels

def build_human_check(cfg, src: str = "batch_01", dst: str = "batch_01h", per_stratum: int = 10,
                      force: bool = False) -> dict:
    """Pick events reviewed by the LLM reviewers, equally from llm_quality gold / rejected / silver,
    and copy their (blind) review files into annotation/<dst>/ with an answer sheet and a key.

    Equal strata (not proportional) so each LLM verdict class gets its own agreement estimate.
    People never see the LLM answers.
    """
    import shutil

    ann = cfg.path("annotation")
    if (ann / dst / "events").exists() and any((ann / dst / "events").iterdir()) and not force:
        raise FileExistsError(f"{ann / dst} already holds review files (and maybe answers); use --force to overwrite")
    items = _read(ann / src / "items.jsonl")
    key = {k["item_id"]: k for k in _read(ann / f"{src}_key" / "key.jsonl")}
    events = {e["event_id"]: e for e in _read(cfg.path("processed") / "k8s" / "events.jsonl")}
    reviewed = sorted({it["event_id"] for it in items})
    strata = defaultdict(list)
    for eid in reviewed:
        strata[events[eid]["gold_impact"].get("llm_quality", "unreviewed")].append(eid)
    rng = random.Random(f"{cfg.seed}:{dst}")
    chosen = []
    for s in ("gold", "rejected", "silver"):
        pool = sorted(strata[s])
        rng.shuffle(pool)
        chosen += pool[:per_stratum]
    chosen_set = set(chosen)
    sub_items = [it for it in items if it["event_id"] in chosen_set]

    (ann / dst / "events").mkdir(parents=True, exist_ok=True)
    (ann / f"{dst}_key").mkdir(parents=True, exist_ok=True)
    for no in sorted({it["event_no"] for it in sub_items}):
        shutil.copyfile(ann / src / "events" / f"{no:03d}.md", ann / dst / "events" / f"{no:03d}.md")
    root = cfg["explore"]["docs_root"]
    with (ann / dst / "answers_template.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "event_no", "doc_id", "answer", "note"])
        for it in sub_items:
            w.writerow([it["item_id"], f"{it['event_no']:03d}", it["doc_id"][len(root):], "", ""])
    with (ann / dst / "items.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for it in sub_items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")
    with (ann / f"{dst}_key" / "key.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for it in sub_items:
            k = dict(key[it["item_id"]])
            k["llm_stratum"] = events[it["event_id"]]["gold_impact"]["llm_quality"]
            f.write(json.dumps(k, ensure_ascii=False) + "\n")
    return {"events": len(chosen), "items": len(sub_items),
            "by_stratum": {s: min(per_stratum, len(strata[s])) for s in ("gold", "rejected", "silver")},
            "roles": dict(Counter(key[it["item_id"]]["role"] for it in sub_items)),
            "event_files": sorted({f"{it['event_no']:03d}.md" for it in sub_items})}


def build_second_reviewer(cfg, src: str = "batch_01h", dst: str = "batch_01h2", force: bool = False) -> dict:
    """Copy a human batch for a second, independent reviewer: same event files and item ids, a blank
    answer sheet, and no answers or key. Import both sheets together into the source batch,
    `kmsdata annotate-import --batch <src> <H1.csv> <H2.csv>`, which reports human-human kappa and keeps
    an impact document `gold` only when both reviewers agree."""
    import shutil

    ann = cfg.path("annotation")
    if (ann / dst / "events").exists() and any((ann / dst / "events").iterdir()) and not force:
        raise FileExistsError(f"{ann / dst} already holds review files (and maybe answers); use --force to overwrite")
    if not (ann / src / "items.jsonl").exists():
        raise FileNotFoundError(f"{ann / src / 'items.jsonl'} not found")
    (ann / dst / "events").mkdir(parents=True, exist_ok=True)
    for p in sorted((ann / src / "events").glob("*.md")):
        shutil.copyfile(p, ann / dst / "events" / p.name)
    for name in ("items.jsonl", "answers_template.csv"):
        shutil.copyfile(ann / src / name, ann / dst / name)
    items = _read(ann / dst / "items.jsonl")
    (ann / dst / "README.md").write_text(
        f"# {dst}: second reviewer for {src}\n\n"
        f"The same {len({it['event_id'] for it in items})} events and {len(items)} items as `{src}`, for a second "
        "person who has **not** seen the first reviewer's answers. Follow `../GUIDELINES.md`.\n\n"
        "1. Copy `answers_template.csv` to `answers_<your id>.csv` and fill the `answer` column (yes / no / unsure).\n"
        "2. Open `review.html` (or the files in `events/`) to read each event.\n"
        f"   Work alone. **Do not open** `../{src}/answers_*.csv`, `../{src}_key/`, `../batch_01/llm/`, "
        "`../batch_01/answers_llm_*.csv`, `../batch_01_key/` or `../../reports/`: they hold other reviewers' "
        "answers or the key.\n"
        f"3. Import both reviewers together: `uv run kmsdata annotate-import --batch {src} "
        f"annotation/{src}/answers_H1.csv annotation/{dst}/answers_<your id>.csv`.\n"
        "   The import reports human-human kappa; an impact document stays `yes` only when both say yes.\n",
        encoding="utf-8", newline="\n")
    return {"events": len({it["event_id"] for it in items}), "items": len(items), "dst": str(ann / dst)}


def compare_human_llm(cfg, human_batch: str = "batch_01h", llm_batch: str = "batch_01") -> dict:
    """Item-level agreement between the human adjudication and the LLM adjudication."""
    ann = cfg.path("annotation")
    hum = {r["item_id"]: r for r in _read(ann / f"{human_batch}_key" / "adjudicated.jsonl")}
    llm = {r["item_id"]: r for r in _read(ann / f"{llm_batch}_key" / "adjudicated_llm.jsonl")}
    common = sorted(set(hum) & set(llm))
    conf = Counter((hum[i]["label"], llm[i]["label"]) for i in common)
    decided = [i for i in common if hum[i]["label"] in ("yes", "no") and llm[i]["label"] in ("yes", "no")]
    res = {
        "items_compared": len(common),
        "confusion_human_x_llm": {f"{h}|{l}": v for (h, l), v in sorted(conf.items())},
        "n_both_decided": len(decided),
        "raw_agreement_decided": (sum(hum[i]["label"] == llm[i]["label"] for i in decided) / len(decided)) if decided else None,
        "kappa_decided": cohen_kappa([hum[i]["label"] for i in decided], [llm[i]["label"] for i in decided]),
    }
    for role in ("impact", "decoy"):
        d = [i for i in decided if hum[i]["role"] == role]
        res[f"agreement_{role}"] = (sum(hum[i]["label"] == llm[i]["label"] for i in d) / len(d)) if d else None
        res[f"n_{role}"] = len(d)
    # event level: does the human event verdict match llm_quality?
    ev = defaultdict(lambda: {"h": set(), "l": set()})
    for i in common:
        if hum[i]["role"] == "impact":
            ev[hum[i]["event_id"]]["h"].add(hum[i]["label"])
            ev[hum[i]["event_id"]]["l"].add(llm[i]["label"])
    verdict = lambda s: "gold" if s == {"yes"} else "rejected" if s == {"no"} else "silver"  # noqa: E731
    pairs = Counter((verdict(v["h"]), verdict(v["l"])) for v in ev.values())
    res["event_verdict_human_x_llm"] = {f"{h}|{l}": n for (h, l), n in sorted(pairs.items())}
    res["event_verdict_agreement"] = sum(n for (h, l), n in pairs.items() if h == l) / max(1, sum(pairs.values()))
    (cfg.path("reports") / f"compare_{human_batch}_vs_llm.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    return res
