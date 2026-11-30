"""Phase 2: survey the Kubernetes corpus and write reports/exploration.md.

Numbers only; the T0/scope proposal is written by the researcher-facing notes
file reports/exploration_notes.md, which is appended verbatim if present.
"""

from __future__ import annotations

import json
import random
import re
import statistics
import subprocess
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from . import gitutil, mdtext
from .config import Config

PR_MERGE_RE = re.compile(r"^Merge pull request #(\d+) from ([^/\s]+)/")
GLOSSARY_DIR = "content/en/docs/reference/glossary/"
API_REF_PREFIX = "/docs/reference/kubernetes-api/"


# ---------------------------------------------------------------- reading blobs

def read_blobs(repo: Path, sha: str, paths: list[str]) -> dict[str, str]:
    proc = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    data = "".join(f"{sha}:{p}\n" for p in paths).encode("utf-8")
    out, _ = proc.communicate(data)
    res, pos = {}, 0
    for p in paths:
        nl = out.index(b"\n", pos)
        header = out[pos:nl].split()
        pos = nl + 1
        if header[-1] == b"missing":
            continue
        size = int(header[2])
        res[p] = out[pos:pos + size].decode("utf-8", "replace")
        pos += size + 1
    return res


# ---------------------------------------------------------------- corpus

@dataclass
class FileStat:
    doc_id: str
    n_tokens: int
    n_headings: int
    fm_error: str | None
    fm_keys: list[str]
    auto_generated: bool
    links_out: list[tuple[str, str | None, str]] = field(default_factory=list)  # (kind, target_doc, method)


def build_url_index(files: dict[str, dict]) -> tuple[dict[str, str], Counter]:
    """URL path (lowercase) -> doc_id, using file paths, front-matter url/slug, and aliases."""
    idx: dict[str, str] = {}
    collisions: Counter = Counter()

    def add(url: str, doc_id: str, how: str):
        key = mdtext.normalize_url_path(url)
        if key in idx and idx[key] != doc_id:
            collisions[how] += 1
            return
        idx.setdefault(key, doc_id)

    for doc_id, fm in files.items():
        add(mdtext.doc_url(doc_id), doc_id, "path")
    for doc_id, fm in files.items():
        if isinstance(fm.get("url"), str):
            add(fm["url"], doc_id, "url")
        if isinstance(fm.get("slug"), str):
            add(mdtext.doc_url(doc_id).rstrip("/").rsplit("/", 1)[0] + "/" + fm["slug"], doc_id, "slug")
        for a in fm.get("aliases") or []:
            if isinstance(a, str):
                add(a, doc_id, "alias")
    return idx, collisions


def explore_corpus(repo: Path, sha: str, docs_root: str, enc) -> dict:
    all_paths = [p for p in _ls(repo, sha, docs_root)]
    md_paths = sorted(p for p in all_paths if p.endswith(".md"))
    texts = read_blobs(repo, sha, md_paths)

    fms, bodies, stats = {}, {}, {}
    shortcode_counts: Counter = Counter()
    shortcode_examples: dict[str, str] = {}
    shortcode_files: dict[str, set] = defaultdict(set)
    fm_key_counts: Counter = Counter()
    fm_errors: Counter = Counter()
    for p in md_paths:
        fm, body, err = mdtext.split_front_matter(texts[p])
        fms[p], bodies[p] = fm, body
        fm_errors[err or "ok"] += 1
        fm_key_counts.update(fm.keys())
        for sc in mdtext.find_shortcodes(body):
            if sc.closing:
                continue
            key = f"{sc.name} ({sc.delim})"
            shortcode_counts[key] += 1
            shortcode_files[key].add(p)
            shortcode_examples.setdefault(key, sc.raw[:160].replace("\n", " "))
        stats[p] = FileStat(p, len(enc.encode(body, disallowed_special=())), len(mdtext.headings(body)),
                            err, sorted(fm.keys()), bool(fm.get("auto_generated")))

    url_idx, collisions = build_url_index(fms)
    redirects = load_redirects(repo, sha)
    static_prefixes = static_doc_prefixes(repo, sha)
    glossary_ids: dict[str, str] = {}
    for p in md_paths:
        if p.startswith(GLOSSARY_DIR):
            glossary_ids[p[len(GLOSSARY_DIR):-3].lower()] = p
            if isinstance(fms[p].get("id"), str):
                glossary_ids.setdefault(fms[p]["id"].lower(), p)
    resolver = Resolver(url_idx, redirects, static_prefixes, glossary_ids)

    link_kind_counts: Counter = Counter()
    link_examples: dict[str, str] = {}
    unresolved_examples: list[dict] = []
    for p in md_paths:
        page_url = mdtext.doc_url(p)
        found: list[tuple[str, str]] = []  # (kind, href-or-target)
        for href, _text in mdtext.markdown_links(bodies[p]):
            found.append((mdtext.classify_href(href), href))
        for href in mdtext.HTML_HREF_RE.findall(bodies[p]):
            if "{{" in href:  # <a href="{{< ref ... >}}"> is counted once, as the shortcode
                continue
            found.append(("html_" + mdtext.classify_href(href), href))
        for sc in mdtext.find_shortcodes(bodies[p]):
            if sc.closing:
                continue
            if sc.name in ("glossary_tooltip", "glossary_definition"):
                found.append((f"shortcode_{sc.name}", sc.params.get("term_id", "")))
            elif sc.name in ("ref", "relref"):
                found.append((f"shortcode_{sc.name}", (sc.positional or ("",))[0]))
            elif sc.name == "api-reference":
                found.append(("shortcode_api-reference", sc.params.get("page", "")))
        for kind, val in found:
            link_kind_counts[kind] += 1
            link_examples.setdefault(kind, f"{p}: {val[:120]}")
            target, method = resolver.resolve(kind, val, p)
            stats[p].links_out.append((kind, target, method))
            if method == "unresolved" and len(unresolved_examples) < 4000:
                unresolved_examples.append({"doc_id": p, "kind": kind, "href": val})

    return {
        "sha": sha,
        "n_files_all": len(all_paths),
        "n_md": len(md_paths),
        "ext_counts": Counter(Path(p).suffix or "(none)" for p in all_paths),
        "top_dirs": Counter(p[len(docs_root):].split("/", 1)[0] for p in md_paths),
        "stats": stats,
        "fm_key_counts": fm_key_counts,
        "fm_errors": fm_errors,
        "content_types": Counter(str(fms[p].get("content_type")) for p in md_paths),
        "content_type_by_doc": {p: str(fms[p].get("content_type")) for p in md_paths},
        "shortcode_counts": shortcode_counts,
        "shortcode_files": {k: len(v) for k, v in shortcode_files.items()},
        "shortcode_examples": shortcode_examples,
        "link_kind_counts": link_kind_counts,
        "link_examples": link_examples,
        "url_collisions": collisions,
        "unresolved_examples": unresolved_examples,
        "n_glossary": sum(1 for p in md_paths if p.startswith(GLOSSARY_DIR)),
        "n_redirect_rules": len(redirects[0]) + len(redirects[1]),
    }


def load_redirects(repo: Path, sha: str) -> tuple[dict[str, str], list[tuple[str, str]]]:
    """Netlify redirect rules from static/_redirects.base: exact map + (prefix, target-prefix) splats."""
    try:
        text = gitutil.show_file(repo, sha, "static/_redirects.base")
    except RuntimeError:
        return {}, []
    exact, splat = {}, []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 2 or parts[0].startswith("#"):
            continue
        src, dst = parts[0], parts[1]
        if src.endswith("*"):
            splat.append((src[:-1].lower(), dst.replace(":splat", "")))
        else:
            exact[mdtext.normalize_url_path(src)] = dst
    return exact, splat


def static_doc_prefixes(repo: Path, sha: str) -> list[str]:
    """URL prefixes served from static/ (e.g. generated kubectl reference), not from markdown."""
    out = gitutil.git(repo, "ls-tree", "-d", "-r", "--name-only", sha, "--", "static/docs/")
    return sorted({"/" + l[len("static/"):].lower().rstrip("/") + "/" for l in out.splitlines() if l.count("/") >= 4})


class Resolver:
    def __init__(self, url_idx, redirects, static_prefixes, glossary_ids):
        self.url_idx = url_idx
        self.exact, self.splat = redirects
        self.static_prefixes = static_prefixes
        self.glossary_ids = glossary_ids

    def _lookup(self, url: str) -> tuple[str | None, str]:
        if url in self.url_idx:
            return self.url_idx[url], "url_index"
        for _ in range(5):  # follow redirect chains
            nxt = self.exact.get(url)
            if nxt is None:
                for src, dst in self.splat:
                    if url.startswith(src):
                        nxt = dst + url[len(src):]
                        break
            if nxt is None or nxt.startswith("http"):
                break
            url = mdtext.normalize_url_path(nxt.split("#")[0])
            if url in self.url_idx:
                return self.url_idx[url], "redirect"
        if any(url.startswith(sp) for sp in self.static_prefixes):
            return None, "static_generated"
        return None, "unresolved"

    def resolve(self, kind: str, val: str, doc_id: str) -> tuple[str | None, str]:
        """Return (target_doc_id, method). method 'external'/'static_generated' are outside the corpus."""
        base_kind = kind.removeprefix("html_")
        if base_kind in ("external", "site_path_other", "empty") or base_kind.startswith("scheme_"):
            return None, "external"
        if kind.startswith("shortcode_glossary"):
            t = self.glossary_ids.get(val.lower())
            return (t, "glossary") if t else (None, "unresolved")
        if kind == "shortcode_api-reference":
            return self._lookup(mdtext.normalize_url_path(API_REF_PREFIX + val.removesuffix(".md")))
        if kind in ("shortcode_ref", "shortcode_relref"):
            if val.startswith("#"):
                return doc_id, "url_index"
            if val.startswith("/") or val.startswith("docs/"):
                url, _ = mdtext.resolve_href("/docs/" + val.lstrip("/").removeprefix("docs/"), "/")
            else:
                # Hugo ref resolves relative paths against the file's directory
                file_dir = mdtext.doc_url(doc_id.rsplit("/", 1)[0] + "/x.md").rsplit("/", 2)[0] + "/"
                url, _ = mdtext.resolve_href(val, file_dir)
            return self._lookup(url) if url else (None, "unresolved")
        url, _anchor = mdtext.resolve_href(val, mdtext.doc_url(doc_id))
        return self._lookup(url) if url else (None, "unresolved")


def _ls(repo: Path, sha: str, prefix: str) -> list[str]:
    out = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", "ls-tree", "-r",
                          "--name-only", sha, "--", prefix], capture_output=True, check=True)
    return [l for l in out.stdout.decode("utf-8").splitlines() if l]


# ---------------------------------------------------------------- history

@dataclass
class Commit:
    sha: str
    parents: list[str]
    date: str
    author: str
    subject: str
    title: str
    files: list[tuple[str, str]]  # (status, path)

    @property
    def is_merge(self) -> bool:
        return len(self.parents) > 1

    @property
    def pr_author(self) -> str:
        m = PR_MERGE_RE.match(self.subject)
        return m.group(2) if m else self.author


def read_history(repo: Path, branch: str) -> list[Commit]:
    fmt = "%x1e%H%x1f%P%x1f%aI%x1f%an%x1f%s%x1f%b%x1f"
    out = subprocess.run(
        ["git", "-C", str(repo), "-c", "core.quotepath=off", "log", branch, "--first-parent",
         "--diff-merges=first-parent", "--name-status", "-M", f"--format={fmt}", "--", "content/"],
        capture_output=True, check=True).stdout.decode("utf-8", "replace")
    commits = []
    for rec in out.split("\x1e")[1:]:
        sha, parents, date, author, subject, body, rest = rec.split("\x1f", 6)
        files = []
        for line in rest.strip().splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                files.append((parts[0][0], parts[-1]))
                if parts[0][0] == "R":  # also count the old path as touched
                    files.append(("R-", parts[1]))
        title = next((l.strip() for l in body.splitlines() if l.strip()), subject)
        commits.append(Commit(sha, parents.split(), date, author, subject, title, files))
    commits.reverse()  # oldest first
    return commits


def history_stats(commits: list[Commit], docs_root: str, ex: dict, seed: int) -> dict:
    bots = [b.lower() for b in ex["bot_author_patterns"]]
    lo, hi = ex["target_min_files"], ex["target_max_files"]

    excl = tuple(docs_root + e for e in ex.get("narrative_exclude", []))

    def en_docs(c: Commit) -> set[str]:
        return {p for s, p in c.files if p.startswith(docs_root) and p.endswith(".md") and s != "R-"}

    def narrative(files: set[str]) -> set[str]:
        return {p for p in files if not p.startswith(excl)}

    rows = []
    for c in commits:
        en = en_docs(c)
        langs = {p.split("/")[1] for _, p in c.files if p.count("/") >= 2}
        rows.append({
            "c": c, "year": c.date[:4], "n_en": len(en),
            "touches_en": bool(en),
            "n_narr": len(narrative(en)),
            "other_lang_only": bool(langs) and "en" not in langs,
            "bot": any(b in c.pr_author.lower() for b in bots),
            "mainline_author_bot": any(b in c.author.lower() for b in bots),
        })
    en_rows = [r for r in rows if r["touches_en"]]
    by_year = Counter(r["year"] for r in en_rows)
    target_by_year = Counter(r["year"] for r in en_rows if lo <= r["n_en"] <= hi and not r["bot"])
    dist = Counter(min(r["n_en"], 51) for r in en_rows)

    narr_target = [r for r in en_rows if lo <= r["n_narr"] <= hi and not r["bot"]]
    narr_by_year = Counter(r["year"] for r in narr_target)
    target = [r for r in en_rows if lo <= r["n_en"] <= hi and not r["bot"]]
    rng = random.Random(seed)
    recent = [r for r in target if r["year"] >= "2023"]
    sample = rng.sample(recent, min(ex["n_sample_commits"], len(recent)))
    sample.sort(key=lambda r: r["c"].date)

    years = sorted(by_year)
    cum_after = {}
    for y in years:
        cum_after[y] = sum(v for k, v in target_by_year.items() if k >= y)

    return {
        "narr_by_year": narr_by_year,
        "narr_after_year_start": {y: sum(v for k, v in narr_by_year.items() if k >= y) for y in years},
        "n_narr_target": len(narr_target),
        "n_commits_touching_content": len(rows),
        "n_touching_en_docs": len(en_rows),
        "merge_share": sum(r["c"].is_merge for r in rows) / max(1, len(rows)),
        "mainline_bot_share": sum(r["mainline_author_bot"] for r in rows) / max(1, len(rows)),
        "pr_author_bot_share": sum(r["bot"] for r in rows) / max(1, len(rows)),
        "other_lang_only_share": sum(r["other_lang_only"] for r in rows) / max(1, len(rows)),
        "by_year": by_year,
        "target_by_year": target_by_year,
        "target_after_year_start": cum_after,
        "files_per_commit": dist,
        "target_share": len(target) / max(1, len(en_rows)),
        "n_target": len(target),
        "sample": sample,
        "first_date": commits[0].date if commits else None,
    }


# ---------------------------------------------------------------- report

def _pct(x: float) -> str:
    return f"{100 * x:.1f}%"


def _table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return "\n".join(out)


def _quantiles(xs: list[int]) -> list:
    xs = sorted(xs)
    q = lambda f: xs[min(len(xs) - 1, int(f * len(xs)))]  # noqa: E731
    return [len(xs), xs[0], q(0.25), q(0.5), q(0.75), q(0.95), xs[-1], round(statistics.mean(xs), 1)]


def _figures(corpus: dict, hist: dict, figdir: Path) -> list[str]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figdir.mkdir(parents=True, exist_ok=True)
    out = []
    tok = [s.n_tokens for s in corpus["stats"].values()]
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.hist([min(t, 20000) for t in tok], bins=50, color="#4a6fa5")
    ax.set_xlabel("tokens per file (capped at 20k)"); ax.set_ylabel("files")
    fig.tight_layout(); fig.savefig(figdir / "tokens_per_file.png", dpi=120); plt.close(fig)
    out.append("figs/tokens_per_file.png")

    d = hist["files_per_commit"]
    xs = list(range(1, 52))
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.bar(xs, [d.get(x, 0) for x in xs], color="#4a6fa5")
    ax.set_yscale("log"); ax.set_xlabel("English doc files changed per commit (51 = 51+)"); ax.set_ylabel("commits (log)")
    fig.tight_layout(); fig.savefig(figdir / "files_per_commit.png", dpi=120); plt.close(fig)
    out.append("figs/files_per_commit.png")

    years = sorted(hist["by_year"])
    fig, ax = plt.subplots(figsize=(7, 3.5))
    ax.bar(years, [hist["by_year"][y] for y in years], color="#c9d6ea", label="touch English docs")
    ax.bar(years, [hist["target_by_year"].get(y, 0) for y in years], color="#4a6fa5", label="target group")
    ax.legend(); ax.set_ylabel("commits"); plt.xticks(rotation=45)
    fig.tight_layout(); fig.savefig(figdir / "commits_per_year.png", dpi=120); plt.close(fig)
    out.append("figs/commits_per_year.png")
    return out


def _ct(p: str, corpus: dict) -> str:
    return corpus["content_type_by_doc"].get(p, "None")


def write_report(cfg: Config, corpus: dict, hist: dict, out: Path) -> None:
    ex, g = cfg["explore"], cfg["go_no_go"]
    stats = corpus["stats"]
    figs = _figures(corpus, hist, out.parent / "figs")

    # link density: count only links that resolve to a different document
    in_deg: Counter = Counter()
    out_cross: dict[str, int] = {}
    method_counts: Counter = Counter()
    internal_total = internal_resolved = 0
    for p, s in stats.items():
        n = 0
        for kind, target, method in s.links_out:
            method_counts[method] += 1
            if method in ("external", "static_generated"):
                continue
            internal_total += 1
            if target is not None:
                internal_resolved += 1
                if target != p:
                    n += 1
                    in_deg[target] += 1
        out_cross[p] = n
    n_files = len(stats)
    with_out = sum(1 for v in out_cross.values() if v > 0)
    isolated = sum(1 for p in stats if out_cross[p] == 0 and in_deg[p] == 0)
    resolve_rate = internal_resolved / max(1, internal_total)
    non_gloss = [p for p in stats if not p.startswith(GLOSSARY_DIR)]
    with_out_ng = sum(1 for p in non_gloss if out_cross[p] > 0)
    _ne = tuple(ex["docs_root"] + e for e in ex.get("narrative_exclude", []))
    _narr = [p for p in stats if not p.startswith(_ne)]
    narr_cov = sum(1 for p in _narr if out_cross[p] > 0) / max(1, len(_narr))
    unresolved_by_kind = Counter(u["kind"] for u in corpus["unresolved_examples"])

    L = []
    L.append("# Phase 2 exploration report: Kubernetes documentation\n")
    L.append(f"Snapshot explored: `{corpus['sha']}` (HEAD of `main` at clone time). "
             "T0 has not been chosen yet, so all corpus numbers are for this snapshot.\n")
    L.append("Generated by `kmsdata explore`. Re-running overwrites this file except the notes "
             "appended from `reports/exploration_notes.md`.\n")

    L.append("## Go/no-go summary\n")
    t0_candidates = hist["target_after_year_start"]
    rows = [
        ["Target-group commits after T0", f">= {g['min_target_commits_after_t0']}",
         "see table in History; e.g. " + ", ".join(f"after {y}-01-01: {t0_candidates[y]}" for y in sorted(t0_candidates)[-5:]), ""],
        ["Internal links that resolve", f">= {_pct(g['min_link_resolve_rate'])}", _pct(resolve_rate),
         "pass" if resolve_rate >= g["min_link_resolve_rate"] else "FAIL"],
        ["Files with >= 1 cross-doc link (all files)", f">= {_pct(g['min_files_with_cross_doc_link'])}",
         _pct(with_out / n_files), "pass" if with_out / n_files >= g["min_files_with_cross_doc_link"] else "FAIL"],
        ["... excluding glossary entries", "", _pct(with_out_ng / max(1, len(non_gloss))), ""],
        ["... narrative scope only", "", _pct(narr_cov), "pass" if narr_cov >= g["min_files_with_cross_doc_link"] else "FAIL"],
        ["Target-group commits, narrative scope", f">= {g['min_target_commits_after_t0']}",
         ", ".join(f"after {y}-01-01: {hist['narr_after_year_start'][y]}" for y in sorted(t0_candidates)[-5:]), ""],
        ["30 sample commits look related", "researcher", "see Sample commits", ""],
    ]
    L.append(_table(["Criterion", "Default threshold", "Measured", "Result"], rows) + "\n")

    L.append("## Corpus structure\n")
    L.append(f"- English docs root: `{ex['docs_root']}` (assumption confirmed)\n"
             f"- Files under root: {corpus['n_files_all']}; markdown: {corpus['n_md']}; "
             f"glossary entries (`{GLOSSARY_DIR}`): {corpus['n_glossary']}\n"
             f"- Auto-generated (`auto_generated: true` in front matter): "
             f"{sum(s.auto_generated for s in stats.values())}\n")
    L.append("File extensions:\n\n" + _table(["ext", "files"], corpus["ext_counts"].most_common()) + "\n")
    L.append("Markdown files per top-level folder:\n\n" + _table(["folder", "files"], corpus["top_dirs"].most_common()) + "\n")
    L.append("Size per file (tokens, `" + cfg["tokenizer"]["encoding"] + "`, body without front matter) and headings per file:\n\n" +
             _table(["metric", "n", "min", "p25", "median", "p75", "p95", "max", "mean"],
                    [["tokens"] + _quantiles([s.n_tokens for s in stats.values()]),
                     ["headings"] + _quantiles([s.n_headings for s in stats.values()])]) + "\n")
    big = sorted(stats.values(), key=lambda s: -s.n_tokens)[:10]
    L.append("Largest files:\n\n" + _table(["doc_id", "tokens", "auto_generated"],
                                            [[s.doc_id, s.n_tokens, s.auto_generated] for s in big]) + "\n")
    L.append(f"![tokens per file]({figs[0]})\n")
    L.append("### Front matter\n")
    L.append("Parse result:\n\n" + _table(["result", "files"], corpus["fm_errors"].most_common()) + "\n")
    L.append("Keys (files containing each key):\n\n" + _table(["key", "files"], corpus["fm_key_counts"].most_common(30)) + "\n")
    L.append("`content_type` values:\n\n" + _table(["content_type", "files"], corpus["content_types"].most_common()) + "\n")
    L.append("### Shortcodes\n")
    L.append("Opening tags only (`<` = `{{< >}}`, `%` = `{{% %}}`, which renders its inner markdown).\n\n" +
             _table(["shortcode", "occurrences", "files", "example"],
                    [[k, v, corpus["shortcode_files"][k], f"`{corpus['shortcode_examples'][k]}`"]
                     for k, v in corpus["shortcode_counts"].most_common()]) + "\n")
    L.append("### Internal link forms\n")
    L.append(_table(["form", "count", "example"],
                    [[k, v, f"`{corpus['link_examples'][k]}`"] for k, v in corpus["link_kind_counts"].most_common()]) + "\n")

    L.append("## Link density\n")
    L.append(f"- Internal links (excluding external and non-docs site paths): {internal_total}; "
             f"resolved to a file: {internal_resolved} ({_pct(resolve_rate)})\n"
             f"- Resolution method counts: " + ", ".join(f"{k}={v}" for k, v in method_counts.most_common()) + "\n"
             f"- Cross-document links (resolved, target != source): {sum(out_cross.values())}; "
             f"mean per file {sum(out_cross.values()) / n_files:.1f}\n"
             f"- Files with >= 1 outgoing cross-doc link: {with_out} ({_pct(with_out / n_files)}); "
             f"excluding glossary: {_pct(with_out_ng / max(1, len(non_gloss)))}\n"
             f"- Files with no incoming and no outgoing cross-doc link: {isolated} ({_pct(isolated / n_files)})\n"
             f"- URL index collisions (two files claiming one URL): " + (", ".join(f"{k}={v}" for k, v in corpus["url_collisions"].items()) or "none") + "\n")
    L.append(f"Redirect rules loaded from `static/_redirects.base`: {corpus['n_redirect_rules']}. "
             "`static_generated` = pages served from `static/docs/` (e.g. the generated kubectl and API "
             "reference HTML), which are not markdown and are counted as outside the corpus.\n")
    ct_rows = defaultdict(lambda: [0, 0, 0])
    narr_excl = tuple(ex["docs_root"] + e for e in ex.get("narrative_exclude", []))
    for p, st in stats.items():
        for key in (f"content_type={_ct(p, corpus)}", "scope=narrative" if not p.startswith(narr_excl) else "scope=excluded"):
            ct_rows[key][0] += 1
            ct_rows[key][1] += out_cross[p] > 0
            ct_rows[key][2] += (out_cross[p] > 0 or in_deg[p] > 0)
    L.append("Cross-doc link coverage by group:\n\n" + _table(
        ["group", "files", "with outgoing cross-doc link", "with any cross-doc link (in or out)"],
        [[k, v[0], _pct(v[1] / v[0]), _pct(v[2] / v[0])] for k, v in sorted(ct_rows.items(), key=lambda kv: -kv[1][0])]) + "\n")
    L.append("Unresolved links by form:\n\n" + _table(["form", "unresolved"], unresolved_by_kind.most_common()) + "\n")
    L.append("Unresolved examples (first 25):\n\n" + _table(["doc_id", "form", "href"],
             [[u["doc_id"], u["kind"], f"`{u['href'][:100]}`"] for u in corpus["unresolved_examples"][:25]]) + "\n")
    top_in = in_deg.most_common(10)
    L.append("Most linked-to documents:\n\n" + _table(["doc_id", "incoming cross-doc links"], top_in) + "\n")

    L.append("## Commit history\n")
    L.append(
        f"History walked: `main`, first-parent only, path `content/` (all languages), from {hist['first_date'][:10]}.\n\n"
        f"- Mainline commits touching `content/`: {hist['n_commits_touching_content']}\n"
        f"- ... touching English doc markdown: {hist['n_touching_en_docs']}\n"
        f"- Share that are merge commits: {_pct(hist['merge_share'])}\n"
        f"- Share whose mainline author is a bot (the merge robot): {_pct(hist['mainline_bot_share'])}\n"
        f"- Share whose PR author is a bot (from `Merge pull request #N from <user>/...`): {_pct(hist['pr_author_bot_share'])}\n"
        f"- Share touching only non-English content: {_pct(hist['other_lang_only_share'])}\n"
        f"- Target group ({ex['target_min_files']}-{ex['target_max_files']} English doc files, PR author not a bot): "
        f"{hist['n_target']} = {_pct(hist['target_share'])} of commits touching English docs\n")
    years = sorted(hist["by_year"])
    L.append("Narrative scope = docs root minus `" + "`, `".join(ex["narrative_exclude"]) + "` "
             "(generated API/config/CLI references, feature-gate pages, glossary, metrics list). "
             f"Narrative target = 2-10 files changed inside that scope: {hist['n_narr_target']} commits in total.\n")
    L.append(_table(["year", "touch English docs", "target (full scope)", "full, from Jan 1 onward",
                     "target (narrative)", "narrative, from Jan 1 onward"],
                    [[y, hist["by_year"][y], hist["target_by_year"].get(y, 0), hist["target_after_year_start"][y],
                      hist["narr_by_year"].get(y, 0), hist["narr_after_year_start"][y]] for y in years]) + "\n")
    L.append(f"![commits per year]({figs[2]})\n")
    d = hist["files_per_commit"]
    buckets = [("1", 1, 1), ("2", 2, 2), ("3-5", 3, 5), ("6-10", 6, 10), ("11-20", 11, 20), ("21-50", 21, 50), ("51+", 51, 51)]
    tot = sum(d.values())
    L.append("English doc files changed per commit:\n\n" + _table(["files", "commits", "share"],
             [[n, sum(d.get(i, 0) for i in range(a, b + 1)), _pct(sum(d.get(i, 0) for i in range(a, b + 1)) / tot)] for n, a, b in buckets]) + "\n")
    L.append(f"![files per commit]({figs[1]})\n")

    L.append("## Sample commits (target group, 2023 onward)\n")
    L.append(f"{len(hist['sample'])} commits sampled with seed {cfg.seed}. For each: is this one coherent "
             "knowledge change, so that the co-edited files really depend on each other?\n")
    for i, r in enumerate(hist["sample"], 1):
        c = r["c"]
        files = sorted({p for s, p in c.files if p.startswith(ex["docs_root"]) and p.endswith(".md") and s != "R-"})
        L.append(f"{i}. `{c.sha[:10]}` {c.date[:10]} — {c.title[:140]}")
        for f in files:
            L.append(f"   - `{f[len(ex['docs_root']):]}`")
    L.append("")

    notes = out.parent / "exploration_notes.md"
    if notes.exists():
        L.append(notes.read_text(encoding="utf-8"))
    out.write_text("\n".join(L) + "\n", encoding="utf-8")


def run(cfg: Config) -> str:
    import tiktoken

    repo = cfg.raw_dir("k8s")
    src = cfg["sources"]["k8s"]
    sha = cfg.read_lock().get("k8s", {}).get("head_sha") or "HEAD"
    enc = tiktoken.get_encoding(cfg["tokenizer"]["encoding"])
    corpus = explore_corpus(repo, sha, cfg["explore"]["docs_root"], enc)
    commits = read_history(repo, src["branch"])
    hist = history_stats(commits, cfg["explore"]["docs_root"], cfg["explore"], cfg.seed)

    interim = cfg.path("interim")
    interim.mkdir(parents=True, exist_ok=True)
    with (interim / "explore_unresolved_links.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for u in corpus["unresolved_examples"]:
            f.write(json.dumps(u, ensure_ascii=False) + "\n")

    out = cfg.path("reports") / "exploration.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    write_report(cfg, corpus, hist, out)
    return str(out)
