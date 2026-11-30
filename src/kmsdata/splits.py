"""Phase 10: dev/test splits (no model is trained, so only two parts) and the RQ4 replay set.

Splits (plan 10, table):
- git events: by time; the first `dev_fraction` of events.jsonl (by timestamp) is dev, the rest test.
  The same cut date splits events_single, and events_rotated follow their commit.
- synthetic events: by target fact; the three labels of one fact share a split.
- link masks: by source document (already assigned in Phase 4 with the same rule).
- external sets: original split if any, else seeded random by id. Text2KGBench comes entirely from the
  original test split, so its sample is split at random within ontology for prompt tuning.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

from .reporting import table
from .parse import write_jsonl


def _read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")] if path.exists() else []


def hash_split(key: str, seed: int, dev_fraction: float) -> str:
    h = int(hashlib.sha256(f"{seed}:{key}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    return "dev" if h < dev_fraction else "test"


def stratified_split(ids_by_group: dict[str, list[str]], seed: int, dev_fraction: float) -> dict[str, str]:
    """Within each group, the first round(f * n) ids of a seeded order go to dev."""
    import random

    out = {}
    for g in sorted(ids_by_group):
        ids = sorted(ids_by_group[g])
        random.Random(f"{seed}:{g}").shuffle(ids)
        k = round(dev_fraction * len(ids))
        for i, x in enumerate(ids):
            out[x] = "dev" if i < k else "test"
    return out


def build_splits(cfg) -> dict:
    f = cfg["splits"]["dev_fraction"]
    seed = cfg.seed
    k8s = cfg.path("processed") / "k8s"
    proc = cfg.path("processed")
    res: dict = {"meta": {"seed": seed, "dev_fraction": f}}

    ev = sorted(_read(k8s / "events.jsonl"), key=lambda e: (e["timestamp"], e["event_id"]))
    n_dev = round(f * len(ev))
    cut = ev[n_dev]["timestamp"]
    res["meta"]["time_cut"] = cut
    res["meta"]["time_cut_rule"] = "dev: timestamp < time_cut; test: timestamp >= time_cut"
    split_ev = {e["event_id"]: ("dev" if e["timestamp"] < cut else "test") for e in ev}
    commit_split = {e["commit_sha"]: s for e, s in ((e, split_ev[e["event_id"]]) for e in ev)}
    res["k8s_events"] = split_ev
    res["k8s_events_single"] = {e["event_id"]: ("dev" if e["timestamp"] < cut else "test")
                                for e in _read(k8s / "events_single.jsonl")}
    res["k8s_events_rotated"] = {e["event_id"]: commit_split[e["commit_sha"]] for e in _read(k8s / "events_rotated.jsonl")}

    syn = _read(k8s / "synthetic_events.jsonl")
    fact_split = {fid: hash_split(fid, seed, f) for fid in sorted({e["target_fact"]["fact_id"] for e in syn})}
    res["k8s_synthetic_events"] = {e["event_id"]: fact_split[e["target_fact"]["fact_id"]] for e in syn}
    res["k8s_link_masks"] = {m["mask_id"]: m["split"] for m in _read(k8s / "link_masks.jsonl")}

    wc = _read(proc / "wikicontradict" / "pairs.jsonl")
    res["wikicontradict"] = {r["pair_id"]: hash_split(r["pair_id"], seed, f) for r in wc}
    tk = _read(proc / "text2kgbench" / "sample.jsonl")
    groups = defaultdict(list)
    for r in tk:
        groups[f"{r['corpus']}/{r['ontology_id']}"].append(r["sentence_id"])
    res["text2kgbench"] = stratified_split(groups, seed, f)
    cq = _read(proc / "clark" / "questions.jsonl")
    if cq:  # local only (not committed); split ids are stored so a local rebuild is reproducible
        res["clark_questions"] = {q["question_id"]: hash_split(q["question_id"], seed, f) for q in cq}
    return res


def to_lists(res: dict) -> dict:
    out = {"meta": res["meta"]}
    for name, m in res.items():
        if name == "meta":
            continue
        out[name] = {"dev": sorted(k for k, v in m.items() if v == "dev"),
                     "test": sorted(k for k, v in m.items() if v == "test")}
    return out


def check_splits(lists: dict, cfg) -> dict:
    k8s = cfg.path("processed") / "k8s"
    problems = {}
    for name, d in lists.items():
        if name == "meta":
            continue
        both = set(d["dev"]) & set(d["test"])
        if both:
            problems[name] = f"{len(both)} ids in both splits"
    # leakage checks specific to the plan's rules
    syn = _read(k8s / "synthetic_events.jsonl")
    s = {x: "dev" for x in lists["k8s_synthetic_events"]["dev"]} | {x: "test" for x in lists["k8s_synthetic_events"]["test"]}
    per_fact = defaultdict(set)
    for e in syn:
        per_fact[e["target_fact"]["fact_id"]].add(s[e["event_id"]])
    if any(len(v) > 1 for v in per_fact.values()):
        problems["synthetic_fact_leak"] = "a fact has events in both splits"
    masks = _read(k8s / "link_masks.jsonl")
    per_doc = defaultdict(set)
    for m in masks:
        per_doc[m["source_doc_id"]].add(m["split"])
    if any(len(v) > 1 for v in per_doc.values()):
        problems["link_mask_doc_leak"] = "a source document has masks in both splits"
    ev = _read(k8s / "events.jsonl")
    dev_max = max((e["timestamp"] for e in ev if e["event_id"] in set(lists["k8s_events"]["dev"])), default="")
    test_min = min((e["timestamp"] for e in ev if e["event_id"] in set(lists["k8s_events"]["test"])), default="z")
    if not dev_max < test_min:
        problems["time_order"] = f"dev max {dev_max} >= test min {test_min}"
    return problems


# ------------------------------------------------------------------ replay (RQ4)

def _first_parents(repo: Path, t0: str, end: str) -> dict[str, str]:
    out = subprocess.run(["git", "-C", str(repo), "rev-list", "--first-parent", "--parents", f"{t0}..{end}"],
                         capture_output=True, check=True).stdout.decode().split("\n")
    return {line.split()[0]: line.split()[1] for line in out if line.strip()}


def build_replay(cfg, time_cut: str) -> dict:
    """Every mainline commit from the test period that changes in-scope documents, in time order.

    The plan lists events.jsonl + events_single.jsonl. Commits that the Phase 5 filters rejected but
    that still change in-scope files (format-only, link-only, trivial, bulk, revert, rename-only,
    delete-only) are included as `kind: other_change`. Without them, an incrementally updated graph
    would drift from the snapshot at each checkpoint for reasons unrelated to the method under test.
    """
    k8s = cfg.path("processed") / "k8s"
    src = cfg["sources"]["k8s"]
    parents = _first_parents(cfg.raw_dir("k8s"), src["t0_sha"], src["end_sha"])
    rows = []
    for e in _read(k8s / "events.jsonl"):
        rows.append({"commit_sha": e["commit_sha"], "timestamp": e["timestamp"], "kind": "event",
                     "event_id": e["event_id"]})
    for e in _read(k8s / "events_single.jsonl"):
        rows.append({"commit_sha": e["commit_sha"], "timestamp": e["timestamp"], "kind": "single",
                     "event_id": e["event_id"]})
    for r in _read(cfg.path("interim") / "rejected_commits.jsonl"):
        if r["rule"] not in ("out_of_scope", "merge") and r.get("n_scope_files", 0) > 0:
            rows.append({"commit_sha": r["commit_sha"], "timestamp": r["timestamp"], "kind": "other_change",
                         "event_id": None, "filter_rule": r["rule"]})
    order = {sha: i for i, sha in enumerate(reversed(list(parents)))}  # rev-list is newest first
    rows = [r for r in rows if r["timestamp"] >= time_cut]
    rows.sort(key=lambda r: order[r["commit_sha"]])
    for i, r in enumerate(rows):
        r["seq"] = i
        r["parent_sha"] = parents[r["commit_sha"]]
    every = cfg["replay"]["checkpoint_every"]
    cps = [{"checkpoint": 0, "after_seq": None, "sha": rows[0]["parent_sha"],
            "note": "corpus state before the first replayed commit"}]
    for i in range(every - 1, len(rows), every):
        cps.append({"checkpoint": len(cps), "after_seq": i, "sha": rows[i]["commit_sha"],
                    "timestamp": rows[i]["timestamp"]})
    if rows and cps[-1]["after_seq"] != len(rows) - 1:
        cps.append({"checkpoint": len(cps), "after_seq": len(rows) - 1, "sha": rows[-1]["commit_sha"],
                    "timestamp": rows[-1]["timestamp"], "note": "end of sequence"})
    out = k8s / "replay"
    write_jsonl(out / "sequence.jsonl", rows)
    write_jsonl(out / "checkpoints.jsonl", cps)
    return {"sequence": len(rows), "checkpoints": len(cps), "kinds": dict(Counter(r["kind"] for r in rows)),
            "first": rows[0]["timestamp"] if rows else None, "last": rows[-1]["timestamp"] if rows else None}


# ------------------------------------------------------------------ materialize

def materialize(cfg, sha: str, out_dir: Path) -> dict:
    """documents/units/edges of the corpus at any SHA, with the exact Phase 3–4 code."""
    from .graph import build_edges
    from .parse import parse_snapshot

    docs, units, excluded, _stats = parse_snapshot(cfg, sha)
    edges, unresolved, _ls = build_edges(cfg, sha, docs, units)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(out_dir / "documents.jsonl", docs)
    write_jsonl(out_dir / "units.jsonl", units)
    write_jsonl(out_dir / "edges.jsonl", edges)
    return {"sha": sha, "documents": len(docs), "units": len(units), "edges": len(edges),
            "unresolved_links": len(unresolved), "dir": str(out_dir)}


# ------------------------------------------------------------------ driver

def run(cfg) -> dict:
    res = build_splits(cfg)
    lists = to_lists(res)
    problems = check_splits(lists, cfg)
    path = cfg.path("processed") / "k8s" / "splits.json"
    path.write_text(json.dumps(lists, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    rp = build_replay(cfg, res["meta"]["time_cut"])
    _report(cfg, lists, problems, rp)
    return {"splits": {k: {s: len(v[s]) for s in ("dev", "test")} for k, v in lists.items() if k != "meta"},
            "time_cut": res["meta"]["time_cut"], "problems": problems, "replay": rp}


def _report(cfg, lists, problems, rp):
    L = ["# Phase 10 splits and replay\n", "Generated by `kmsdata splits`. Ids per split are in "
         "`data/processed/k8s/splits.json`.\n", "## Splits\n",
         table(["dataset", "rule", "dev", "test", "dev share"],
                [[k, RULES.get(k, ""), len(v["dev"]), len(v["test"]),
                  f"{len(v['dev']) / max(1, len(v['dev']) + len(v['test'])):.1%}"]
                 for k, v in lists.items() if k != "meta"]) + "\n",
         f"Time cut for git events: **{lists['meta']['time_cut']}** (dev before, test from then on).\n",
         "Checks: " + ("all passed (no id in two splits; synthetic facts and link-mask source documents never "
                       "span splits; every dev event is older than every test event)." if not problems
                       else f"**problems: {problems}**") + "\n",
         "## Replay set (RQ4)\n",
         f"`replay/sequence.jsonl`: {rp['sequence']} mainline commits of the test period ({rp['first']} → "
         f"{rp['last']}), in history order: " + ", ".join(f"{k} {v}" for k, v in rp["kinds"].items()) + ".\n",
         "`other_change` entries are commits that the Phase 5 filters rejected but that still change "
         "in-scope documents. They are included so that incremental updates can track the real corpus state; "
         "the plan listed only events and single-file events (deviation, reported).\n",
         f"`replay/checkpoints.jsonl`: {rp['checkpoints']} checkpoints, every "
         f"{cfg['replay']['checkpoint_every']} commits plus the start and end state. Build the full graph at a "
         "checkpoint with `kmsdata materialize --sha <sha>` (same code as Phases 3–4; UI strings from T0).\n"]
    (cfg.path("reports") / "splits_replay.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")


RULES = {
    "k8s_events": "time (first 30% dev)",
    "k8s_events_single": "same time cut",
    "k8s_events_rotated": "follows its commit",
    "k8s_synthetic_events": "by target fact (seeded hash)",
    "k8s_link_masks": "by source document (Phase 4)",
    "wikicontradict": "random by pair (seeded hash)",
    "text2kgbench": "random within ontology",
    "clark_questions": "random by question (local only)",
}
