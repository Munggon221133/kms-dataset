"""Cross-file consistency rules collected from every phase (used by `kmsdata validate`)."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


def _read(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.open(encoding="utf-8")] if p.exists() else []


def check_all(cfg) -> dict[str, list[str]]:
    k8s = cfg.path("processed") / "k8s"
    out: dict[str, list[str]] = {}

    def fail(rule: str, msg: str):
        out.setdefault(rule, []).append(msg)

    docs, units, edges = _read(k8s / "documents.jsonl"), _read(k8s / "units.jsonl"), _read(k8s / "edges.jsonl")
    if units:
        uid = Counter(u["unit_id"] for u in units)
        for k, v in uid.items():
            if v > 1:
                fail("unit_id unique (P3)", k)
        doc_ids = {d["doc_id"] for d in docs}
        per_doc = Counter(u["doc_id"] for u in units)
        for d in docs:
            if per_doc[d["doc_id"]] != d["n_units"]:
                fail("documents.n_units matches units (P3)", d["doc_id"])
        for u in units:
            if u["doc_id"] not in doc_ids:
                fail("unit belongs to a document (P3)", u["unit_id"])
        ids = set(uid) | doc_ids
        parents = Counter(e["target"] for e in edges if e["edge_type"] == "CONTAINS")
        for e in edges:
            if e["source"] not in ids or e["target"] not in ids:
                fail("edge endpoints exist (P4)", e["edge_id"])
        for u in units:
            want = 0 if u["unit_type"] == "document" else 1
            if parents[u["unit_id"]] != want:
                fail("CONTAINS is a tree (P4)", u["unit_id"])
        eids = {e["edge_id"] for e in edges}
        for m in _read(k8s / "link_masks.jsonl"):
            if m["edge_id"] not in eids or m["source_unit_id"] not in uid:
                fail("link mask points to a real edge and unit (P4)", m["mask_id"])
        a = {m["mask_id"] for m in _read(k8s / "link_masks.jsonl")}
        b = {m["mask_id"] for m in _read(k8s / "link_masks_no_anchor.jsonl")}
        if a != b:
            fail("both link-mask variants have the same masks (P4)", f"{len(a ^ b)} differ")

    for name in ("events.jsonl", "events_single.jsonl", "events_rotated.jsonl", "synthetic_events.jsonl"):
        rows = _read(k8s / name)
        for k, v in Counter(e["event_id"] for e in rows).items():
            if v > 1:
                fail(f"event_id unique in {name}", k)
        for e in rows:
            if e["trigger"]["doc_id"] in e["gold_impact"]["doc_ids"] or (
                    e["trigger"].get("old_doc_id") and e["trigger"]["old_doc_id"] in e["gold_impact"]["doc_ids"]):
                fail(f"trigger not in its own impact ({name})", e["event_id"])

    syn = _read(k8s / "synthetic_events.jsonl")
    fact_ids = {f["fact_id"] for f in _read(cfg.path("interim") / "target_facts.jsonl")}
    for e in syn:
        if fact_ids and e["target_fact"]["fact_id"] not in fact_ids:
            fail("synthetic event refers to a target fact (P7)", e["event_id"])
        bc = e.get("blind_check") or {}
        if not bc.get("matched"):
            fail("kept synthetic events passed the 7.4 blind check", e["event_id"])

    ev_ids = {e["event_id"] for e in _read(k8s / "events.jsonl")} | {e["event_id"] for e in syn}
    prev = None
    for rate in cfg["mislabel"]["rates"]:
        p = k8s / "mislabel_variants" / f"rate_{round(rate * 100)}.jsonl"
        rows = _read(p)
        if not rows:
            continue
        if {r["event_id"] for r in rows} != ev_ids:
            fail("mislabel variant covers exactly events + synthetic (P8)", p.name)
        flipped = {r["event_id"] for r in rows if r["flipped"]}
        if abs(len(flipped) / len(rows) - rate) > 0.01:
            fail("mislabel rate within 1 point (P8)", p.name)
        if prev is not None and not prev <= flipped:
            fail("mislabel flips are nested (P8)", p.name)
        prev = flipped

    sp = k8s / "splits.json"
    if sp.exists():
        lists = json.loads(sp.read_text(encoding="utf-8"))
        for name, d in lists.items():
            if name != "meta" and set(d["dev"]) & set(d["test"]):
                fail("no id in two splits (P10)", name)
        cover = {"k8s_events": "events.jsonl", "k8s_synthetic_events": "synthetic_events.jsonl",
                 "k8s_events_single": "events_single.jsonl"}
        for name, fname in cover.items():
            rows = _read(k8s / fname)
            if rows and {e["event_id"] for e in rows} != set(lists[name]["dev"]) | set(lists[name]["test"]):
                fail("splits cover every record (P10)", name)
        masks = _read(k8s / "link_masks.jsonl")
        if masks and {m["mask_id"] for m in masks} != set(lists["k8s_link_masks"]["dev"]) | set(lists["k8s_link_masks"]["test"]):
            fail("splits cover every record (P10)", "k8s_link_masks")
    # experiment_set/ is tested on T0 only: every page an event replaces or must (not) flag is in its knowledge base
    proj = cfg.path("processed").parents[1]
    es = proj / "experiment_set"
    contested = {e["event_id"] for e in syn if e.get("contested")}
    for r in _read(es / "incoming_documents" / "index.jsonl"):
        if r["event_id"] in contested:
            fail("contested synthetic events stay out of experiment_set (v0.2)", r["event_id"])
        if r.get("base_kb") != "T0":
            fail("experiment_set events run on T0 (P11)", r["event_id"])
        exp = json.loads((es / r["folder"] / "expected.json").read_text(encoding="utf-8"))
        need = exp.get("must_flag_documents", []) + exp.get("must_not_flag_documents", [])
        if exp["upload_as"] == "existing_knowledge_update":
            need.append(exp["document_path_in_kb"])
        for p in need:
            if not (es / p).is_file():
                fail("experiment_set events run on T0 (P11)", f"{r['event_id']}: {p}")

    seq = _read(k8s / "replay" / "sequence.jsonl")
    cps = _read(k8s / "replay" / "checkpoints.jsonl")
    if seq and cps:
        if cps[0]["sha"] != seq[0]["parent_sha"] or any(seq[c["after_seq"]]["commit_sha"] != c["sha"] for c in cps[1:]):
            fail("replay checkpoints match the sequence (P10)", "checkpoints.jsonl")
    return out
