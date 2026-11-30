"""Phase 7.1: target-fact candidates from the T0 corpus (no LLM).

A target fact is something stated in several documents; if it changes, they must all change.
Candidates (plan 7.1 step 1): inline code (flags, fields, defaults), version numbers, and numbers
with units. Grouped by identical text (step 2) and kept when they occur in 3..15 documents.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter, defaultdict

from .reporting import quantiles, table

PROSE_TYPES = {"paragraph", "list", "table"}
_PLACEHOLDER_RE = re.compile(r"\[\[[^\]]*\]\]")
_MD_LINK_URL_RE = re.compile(r"\]\([^)]*\)")
_INLINE_CODE_RE = re.compile(r"(?<!`)`([^`\n]{2,80})`(?!`)")
_VERSION_RE = re.compile(r"(?<![\w.\-/])v?\d+\.\d+(?:\.\d+)?(?![\w.]*\d)(?![\w\-/])")
_QUANTITY_RE = re.compile(
    r"(?<![\w.])(\d+(?:\.\d+)?)\s?(ms|milliseconds?|s|seconds?|minutes?|mins?|hours?|h|days?|"
    r"Ki|Mi|Gi|Ti|KiB|MiB|GiB|TiB|KB|MB|GB|TB|k|m|%|cores?|CPUs?|vCPUs?|pods?|nodes?|"
    r"containers?|replicas?|requests?|bytes?|characters?)(?![\w])")
_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")


def classify_code(v: str) -> str:
    if v.startswith("--") or re.match(r"^-[a-zA-Z]$", v):
        return "flag"
    if re.match(r"^--?[\w\-]+=", v):
        return "flag_with_value"
    if re.match(r"^[\w.\-/]+\s*[:=]\s*\S+", v) and " " not in v.strip():
        return "key_value"
    if re.match(r"^[\w\-]+(\.[\w\-]+)+(/v\d\w*)?$", v) and not re.match(r"^v?\d", v):
        return "dotted_name"          # fields like spec.containers, groups like apps.k8s.io
    if re.match(r"^[a-z][a-zA-Z0-9]*[A-Z][a-zA-Z0-9]*$", v):
        return "camel_field"          # podSubnet, maxSurge
    if re.match(r"^[\w.\-]*/v\d\w*$", v) or re.match(r"^v\d+(alpha|beta)\d+$", v):
        return "api_version"
    if v.startswith("/") or re.match(r"^[\w.\-]+/[\w.\-/]+$", v):
        return "path"
    if re.match(r"^(kubectl|kubeadm|kubelet|helm|minikube|docker|crictl|curl|systemctl|sudo)\b", v):
        return "command"
    if re.match(r"^[A-Z][a-zA-Z]+$", v):
        return "kind_or_term"         # Pod, ConfigMap, NoSchedule
    if re.match(r"^[\d.]+[a-zA-Z%]*$", v):
        return "value"
    return "other"


def sentence_around(text: str, start: int, end: int, limit: int = 320) -> str:
    """The sentence (or line) of `text` containing [start, end)."""
    bounds = [0] + [m.end() for m in _SENT_SPLIT_RE.finditer(text)] + [len(text)]
    for a, b in zip(bounds, bounds[1:]):
        if a <= start < b:
            s = text[a:b].strip()
            if len(s) > limit:
                rel = start - a
                lo = max(0, rel - limit // 2)
                s = ("…" if lo else "") + s[lo:lo + limit].strip() + "…"
            return s
    return text[max(0, start - 150): end + 150].strip()


def extract_mentions(units: list[dict]) -> list[dict]:
    out = []
    for u in units:
        if u["unit_type"] not in PROSE_TYPES:
            continue
        text = _MD_LINK_URL_RE.sub("]()", _PLACEHOLDER_RE.sub(" ", u["text"]))
        spans = []
        for m in _INLINE_CODE_RE.finditer(text):
            v = m.group(1).strip()
            if len(v) < 2 or not re.search(r"[A-Za-z0-9]", v):
                continue
            spans.append(("inline_code", classify_code(v), v, m.start(), m.end()))
        code_spans = [(s, e) for _, _, _, s, e in spans]
        in_code = lambda p: any(s <= p < e for s, e in code_spans)  # noqa: E731
        for m in _VERSION_RE.finditer(text):
            if not in_code(m.start()):
                spans.append(("version", "version", m.group(0), m.start(), m.end()))
        for m in _QUANTITY_RE.finditer(text):
            if not in_code(m.start()):
                v = f"{m.group(1)} {m.group(2)}"
                spans.append(("quantity", "quantity", v, m.start(), m.end()))
        for kind, sub, v, s, e in spans:
            out.append({"kind": kind, "subtype": sub, "value": v, "unit_id": u["unit_id"],
                        "doc_id": u["doc_id"], "sentence": sentence_around(text, s, e)})
    return out


def group_candidates(mentions: list[dict], lo: int, hi: int) -> tuple[list[dict], Counter]:
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for m in mentions:
        groups[(m["kind"], m["value"])].append(m)
    stats: Counter = Counter()
    out = []
    for (kind, value), ms in sorted(groups.items()):
        docs = sorted({m["doc_id"] for m in ms})
        n = len(docs)
        stats[f"{kind}:groups_total"] += 1
        stats[f"{kind}:{'lt' if n < lo else 'gt' if n > hi else 'kept'}"] += 1
        if not lo <= n <= hi:
            continue
        seen, mentions_out = set(), []
        for m in ms:
            k = (m["unit_id"], m["sentence"])
            if k not in seen:
                seen.add(k)
                mentions_out.append({"unit_id": m["unit_id"], "doc_id": m["doc_id"], "sentence": m["sentence"]})
        out.append({
            "candidate_id": hashlib.sha256(f"{kind}\x1f{value}".encode()).hexdigest()[:16],
            "kind": kind,
            "subtype": Counter(m["subtype"] for m in ms).most_common(1)[0][0],
            "value": value,
            "n_docs": n,
            "n_units": len({m["unit_id"] for m in ms}),
            "n_mentions": len(mentions_out),
            "doc_ids": docs,
            "mentions": mentions_out,
        })
    return out, stats


def run(cfg) -> dict:
    from .parse import write_jsonl

    fc = cfg["facts"]
    units = [json.loads(line) for line in (cfg.path("processed") / "k8s" / "units.jsonl").open(encoding="utf-8")]
    mentions = extract_mentions(units)
    cands, stats = group_candidates(mentions, fc["min_docs"], fc["max_docs"])
    write_jsonl(cfg.path("interim") / "fact_candidates.jsonl", cands)
    _report(cfg, units, mentions, cands, stats)
    return {"mentions": len(mentions), "candidates": len(cands),
            "by_kind": dict(Counter(c["kind"] for c in cands))}


def _report(cfg, units, mentions, cands, stats):
    fc = cfg["facts"]
    L = ["# Phase 7.1 target-fact candidates (no LLM)\n",
         f"Source: `units.jsonl` at T0 (`{cfg['sources']['k8s']['t0_sha'][:10]}`), prose units only "
         f"({', '.join(sorted(PROSE_TYPES))}); code blocks and `[[shortcode]]` placeholders are skipped. "
         "Generated by `kmsdata facts`.\n",
         f"Grouping: identical text within each kind; a group is kept when it occurs in "
         f"{fc['min_docs']}–{fc['max_docs']} documents (of {len({u['doc_id'] for u in units})}).\n",
         "## Counts\n"]
    rows = []
    for kind in ("inline_code", "version", "quantity"):
        rows.append([kind, sum(1 for m in mentions if m["kind"] == kind), stats[f"{kind}:groups_total"],
                     stats[f"{kind}:lt"], stats[f"{kind}:kept"], stats[f"{kind}:gt"]])
    L.append(table(["kind", "mentions", "groups", f"< {fc['min_docs']} docs", "kept", f"> {fc['max_docs']} docs"], rows) + "\n")
    L.append(f"**Candidates kept: {len(cands)}** (written to `data/interim/fact_candidates.jsonl`).\n")
    sub = Counter((c["kind"], c["subtype"]) for c in cands)
    L.append("Kept candidates by subtype:\n\n" + table(["kind", "subtype", "candidates"],
             [[k, s, n] for (k, s), n in sub.most_common()]) + "\n")
    L.append(table(["metric", "n", "min", "p25", "median", "p75", "p95", "max", "mean"], [
        ["documents per candidate"] + quantiles([c["n_docs"] for c in cands]),
        ["mentions per candidate"] + quantiles([c["n_mentions"] for c in cands]),
    ]) + "\n")
    import random
    rng = random.Random(cfg.seed)
    L.append("## Random sample of 25 candidates\n")
    for c in sorted(rng.sample(cands, min(25, len(cands))), key=lambda c: (c["kind"], c["value"])):
        ex = c["mentions"][0]["sentence"].replace("|", "\\|")
        L.append(f"- **{c['kind']}/{c['subtype']}** `{c['value']}`: {c['n_docs']} docs, {c['n_mentions']} mentions. "
                 f"e.g. \"{ex[:200]}\"")
    L.append("")
    (cfg.path("reports") / "fact_candidates.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
