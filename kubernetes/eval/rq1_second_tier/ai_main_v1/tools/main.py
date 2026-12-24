"""Main set (60 TEST facts): candidate pools and blinded judge batches, built with the pilot's code and rubric.
Run from the kms-dataset root:
    main.py build --graph-repo ../agentic-knowledge-management     pools and blinded batches; refuses to overwrite a frozen build
    main.py check                                                  the frozen package is intact and blinded
    main.py import --judge judge_a --model claude-opus-5-6         answers/<judge>/batch_NNN.jsonl -> internal/judgments/
    main.py analyze                                                agreement so far -> internal/analysis/
    main.py consensus                                              agreed labels per unit -> internal/private_agreement/
Judge B: tools/judge_b.py (the pilot's Codex runner, pointed at this folder).

Differences from ai_pilot_v2, on purpose:
- primary scenario only (the superseding value); a conflicting event that gives another value is not judged;
- no annotator pages: this round is two AI judges, no person;
- no hand-made lexicon, so no P12 pool. P11 (units that contain the old value literally) is kept, 15 per fact.
The labels this produces are provisional: agreement of two models, never accuracy.
"""
import argparse, collections, hashlib, json, os, random, shutil, sys, time

BASE = "kubernetes/eval/rq1_second_tier/"
OUT = BASE + "ai_main_v1/"
INT = OUT + "internal/"
sys.dont_write_bytecode = True
sys.path[:0] = [BASE + "ai_pilot_v2/tools"]
import v2  # noqa: E402  (adds ../tools and ai_pilot_v1/tools to sys.path)
import build_annotation_tool, build_pool  # noqa: E402
from build_pool import LEAF, SEED, norm  # noqa: E402
from pilot import rows, write  # noqa: E402

K = 15  # leaf units per fact and pool, as in the pilot


def main_facts():
    """The main facts; stops unless facts.jsonl, index.jsonl and splits.json all say TEST."""
    facts = [f for f in rows(BASE + "facts.jsonl") if f["phase"] == "main"]
    assert facts and all(f["split"] == "test" for f in facts), "main facts are not all TEST"
    test = {e["event_id"]: e for e in rows("kubernetes/eval/incoming_documents/index.jsonl") if e["split"] == "test"}
    with open("kubernetes/eval/splits.json", encoding="utf-8") as fh:
        split_test = set(json.load(fh)["k8s_synthetic_events"]["test"])
    for f in facts:
        for e in f["event_ids"]:
            assert e in test and e in split_test, f"{e} is not verifiably TEST"
    return facts, test


def pools(facts, index, graph_repo):
    """The existing pools (P0-P4, P6) plus the pilot's P7 changed units, P8 RELATED, P10 random and P11 literal."""
    ids = {f["fact_id"] for f in facts}
    original = [c for c in rows(BASE + "candidates.jsonl") if c["fact_id"] in ids]
    units = rows("data/processed/k8s/units.jsonl")
    byid = {u["unit_id"]: u for u in units}
    leaves = [u["unit_id"] for u in units if u["unit_type"] in LEAF]
    under = collections.defaultdict(list)
    for u in leaves:
        under[byid[u]["parent_id"]].append(u)
    pool = {f["fact_id"]: {c["unit_id"]: dict(c, pool_sources=list(c["pool_sources"])) for c in original if c["fact_id"] == f["fact_id"]}
            for f in facts}
    changed, seeds = {}, {}
    for f in facts:
        fid = f["fact_id"]
        changed[fid] = set()
        for e in f["event_ids"]:
            if index[e]["upload_as"] != "existing_knowledge_update":
                continue
            folder = "kubernetes/eval/" + index[e]["folder"]
            with open(folder + "/expected.json", encoding="utf-8") as fh:
                path = json.load(fh)["document_path_in_kb"]
            with open(path, encoding="utf-8") as o, open(folder + "/document.md", encoding="utf-8") as n:
                new = {l.strip() for l in n}
                gone = [l.strip() for l in o if l.strip() not in new and len(l.strip()) >= 15]
            doc = path.replace("kubernetes/docs/", "content/en/docs/")
            changed[fid] |= {u for u in leaves if byid[u]["doc_id"] == doc and any(l in (byid[u].get("raw_text") or "") for l in gone)}
        stated = changed[fid] | {c["unit_id"] for c in original if c["fact_id"] == fid and c["in_old_gold"]}
        seeds[fid] = {byid[u]["parent_id"] for u in stated}
    all_seeds = set().union(*seeds.values())
    related, rel_sha = collections.defaultdict(list), hashlib.sha256()
    with open(graph_repo + "/output/exp-impact-01/edges_related.jsonl", "rb") as fh:
        for l in fh:
            rel_sha.update(l)
            e = json.loads(l)
            if e["source"] not in all_seeds and e["target"] not in all_seeds:
                continue
            ranks = [r for r in (e["attrs"]["rank_source"], e["attrs"]["rank_target"]) if r]
            if ranks and min(ranks) <= 5:  # the run's own load criterion, top_k:5
                related[e["source"]].append((-e["attrs"]["cosine"], e["target"]))
                related[e["target"]].append((-e["attrs"]["cosine"], e["source"]))

    def add(f, uid, src):
        cur = pool[f["fact_id"]]
        if uid not in cur:
            u = byid[uid]
            cur[uid] = {"fact_id": f["fact_id"], "unit_id": uid, "doc_id": u["doc_id"], "unit_type": u["unit_type"],
                        "content_hash": u["content_hash"], "in_old_gold": False, "pool_sources": []}
        cur[uid]["pool_sources"].append(src)

    texts = {u: norm(byid[u]["text"] + " " + (byid[u].get("raw_text") or "")) for u in leaves}
    bm = build_pool.BM25([build_pool.toks(texts[u]) for u in leaves])
    literal = []
    for f in facts:
        fid = f["fact_id"]
        for u in sorted(changed[fid]):
            add(f, u, {"pool": "P7_changed_units"})
        got = []
        for _, sec in sorted(x for s in seeds[fid] for x in related.get(s, [])):
            got += [u for u in under[sec] if u not in got]
        for rank, u in enumerate(got[:K], 1):
            add(f, u, {"pool": "P8_related", "rank": rank})
        ov = norm(f["old_value"]).rstrip(".")
        hits = {i for i, u in enumerate(leaves) if ov in texts[u]}
        missing = {i for i in hits if leaves[i] not in pool[fid]}
        ranked = [i for _, i in bm.scores(build_pool.toks(f["statement"]), missing)][:K]
        for i in ranked:
            add(f, leaves[i], {"pool": "P11_literal"})
        literal.append({"fact_id": fid, "literal_units": len(hits), "already_pooled": len(hits) - len(missing),
                        "added": len(ranked), "left_out_over_budget": len(missing) - len(ranked)})
        rng = random.Random(f"{SEED}-main-{fid}")  # last, so a control is in no other pool
        for u in rng.sample([u for u in leaves if u not in pool[fid]], K):
            add(f, u, {"pool": "P10_random"})
    return pool, literal, rel_sha.hexdigest()


def primary(facts, index):
    """v2.scenarios for one value per fact: the superseding one, or the conflicting one when no superseding event exists."""
    out = []
    for f in facts:
        ev = {}
        for e in f["event_ids"]:
            folder = "kubernetes/eval/" + index[e]["folder"]
            with open(folder + "/expected.json", encoding="utf-8") as fh:
                x = json.load(fh)
            with open(folder + "/document.md", encoding="utf-8") as fh:
                ev[e] = {"kind": index[e]["expected_classification"], "upload_as": index[e]["upload_as"],
                         "value": v2.norm_value(x["fact"]["new_value"]), "doc": fh.read()}
        kind = "superseding" if any(v["kind"] == "superseding" for v in ev.values()) else "conflicting"  # one fact has no superseding event
        sup = {v["value"] for v in ev.values() if v["kind"] == kind}
        assert len(sup) == 1, (f["fact_id"], sup)
        value = sup.pop()
        ids = [e for e, v in ev.items() if v["kind"] == kind]
        edit = [e for e in ids if ev[e]["upload_as"] == "existing_knowledge_update"]
        evidence = build_annotation_tool.trigger_diff(index, {"event_ids": edit})[1] if edit else v2.excerpt(ev[ids[0]]["doc"], value)
        assert evidence.strip(), f["fact_id"]
        literal = value.replace("`", "").lower() in evidence.replace("`", "").lower()  # false when the page paraphrases the value
        out.append({**f, "fact_id": f"{f['fact_id']}-s1", "base_fact_id": f["fact_id"], "scenario": "s1", "priority": "primary",
                    "old_value": v2.norm_value(f["old_value"]), "new_value": value, "new_value_in_facts_jsonl": f["new_value"],
                    "value_event_ids": ids, "event_ids": ids + [e for e, v in ev.items() if v["kind"] == "additive"],
                    "evidence": evidence, "evidence_from": (edit or ids)[0], "scenario_from": kind, "value_literal_in_evidence": literal, "guideline_version": "0.2"})
    return sorted(out, key=lambda s: s["base_fact_id"])


def build(a):
    if os.path.exists(INT + "manifest.json"):
        sys.exit("the main round is frozen: internal/manifest.json exists")
    facts, index = main_facts()
    pool, literal, rel_sha = pools(facts, index, a.graph_repo)
    scen = primary(facts, index)
    byid = v2.load_units()
    cand = []
    for s in scen:
        cur = pool[s["base_fact_id"]]
        order = list(range(1, len(cur) + 1))
        random.Random(f"{SEED}-main-order-{s['fact_id']}").shuffle(order)
        ov = norm(s["old_value"])
        cand += [{**c, "lexical": "exact" if ov in norm(v2.plain(byid[c["unit_id"]])) else None, "fact_id": s["fact_id"], "base_fact_id": s["base_fact_id"], "display_order": o, "pool_version": "ai-main-v1"}
                 for (_, c), o in zip(sorted(cur.items()), order)]
    os.makedirs(INT, exist_ok=True)
    shutil.copy(BASE + "ai_pilot_v2/internal/llm_annotator_v2.md", INT + "llm_annotator_v2.md")  # the same rubric, byte for byte
    write(INT + "facts.jsonl", scen)
    write(INT + "candidates.jsonl", cand)
    write(INT + "literal_coverage.jsonl", literal)
    build_pool.ROOT = build_annotation_tool.ROOT = v2.INT = INT
    data, _, _ = build_annotation_tool.load_phase("main")
    by = {s["fact_id"]: s for s in scen}
    for f in data:
        f.update(diff=by[f["fact_id"]]["evidence"], trigger_doc="", event_types=[])
    data = [f for f in data if f["items"]]
    man = v2.batches(data, OUT + "packages/judge_a/batches/")
    assert man == v2.batches(data, OUT + "judge_b_blind_export/batches/")
    v2.dump(INT + "batches_r1.json", man)
    for j in ("judge_a", "judge_b"):
        os.makedirs(OUT + f"answers/{j}", exist_ok=True)
    pilot = BASE + "ai_pilot_v2/"  # Judge B gets the pilot's instruction, guideline text and answer schema unchanged
    for x in ("00_INSTRUCTIONS.md", "01_ANNOTATION_GUIDELINES.md", "output_schema.json"):
        shutil.copy(pilot + "judge_b_blind_export/" + x, OUT + "judge_b_blind_export/" + x)
    os.makedirs(INT + "judge_b_codex", exist_ok=True)
    shutil.copy(pilot + "internal/judge_b_codex/instruction.txt", INT + "judge_b_codex/instruction.txt")
    files = ["internal/llm_annotator_v2.md", "internal/facts.jsonl", "internal/candidates.jsonl", "internal/batches_r1.json",
             "internal/judge_b_codex/instruction.txt", "judge_b_blind_export/output_schema.json"]
    v2.dump(INT + "manifest.json", {
        "round": "ai_main_v1", "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seed": SEED, "split": "test",
        "scenarios": [s["fact_id"] for s in scen], "candidates": len(cand), "batches": len(man), "prompt_version": v2.VERSION,
        "pools": dict(collections.Counter(p["pool"] for c in cand for p in c["pool_sources"])),
        "related": {"sha256": rel_sha, "criterion": "top_k:5", "run": "exp-impact-01"},
        "sha256": {d: v2.file_sha(OUT + d) for d in files},
        "source_sha256": {p: v2.file_sha(p) for p in (BASE + "facts.jsonl", BASE + "candidates.jsonl", "data/processed/k8s/units.jsonl")}})
    print(json.dumps({"scenarios": len(scen), "candidates": len(cand), "batches": len(man),
                      "literal_left_out": sum(x["left_out_over_budget"] for x in literal)}))


def use_main():
    """Point the pilot's code at this folder; its import, analysis and Judge B runner read these names."""
    v2.OUT, v2.INT, v2.PKG, v2.EXPORT = OUT, INT, OUT + "packages/", OUT + "judge_b_blind_export/"
    v2.BATCHES = {"judge_a": OUT + "packages/judge_a/batches/", "judge_b": OUT + "judge_b_blind_export/batches/"}


def check(a=None):
    """The frozen package is intact, the same for both judges, TEST only, and shows no judge where a unit came from."""
    with open(INT + "manifest.json", encoding="utf-8") as fh:
        man = json.load(fh)
    for d, h in {**{OUT + d: h for d, h in man["sha256"].items()}, **man["source_sha256"]}.items():
        assert v2.file_sha(d) == h, f"{d} changed after freezing"
    with open(INT + "batches_r1.json", encoding="utf-8") as fh:
        batches = json.load(fh)
    cand = {(c["fact_id"], c["unit_id"]): c for c in rows(INT + "candidates.jsonl")}
    seen = [(m["fact_id"], u) for m in batches.values() for u in m["unit_ids"]]
    assert sorted(seen) == sorted(cand) and len(set(seen)) == len(seen), "batches and candidates differ"
    main_facts()
    hidden = {p["pool"] for c in cand.values() for p in c["pool_sources"]} | {"pool_sources", "in_old_gold", "P10", "random control"}
    for name, m in batches.items():
        a_, b_ = (OUT + f + name + ".md" for f in ("packages/judge_a/batches/", "judge_b_blind_export/batches/"))
        assert v2.file_sha(a_) == v2.file_sha(b_) == m["sha256"], f"{name} was edited after freezing"
        with open(a_, encoding="utf-8") as fh:
            text = fh.read()
        assert not [h for h in hidden if h in text], f"{name} shows a pool name"
    for c in cand.values():
        pools = [p["pool"] for p in c["pool_sources"]]
        assert pools == ["P10_random"] or "P10_random" not in pools, "a random control is also in another pool"
    print(json.dumps({"ok": True, "scenarios": len(man["scenarios"]), "units": len(seen), "batches": len(batches)}))


def consensus(a=None):
    """internal/analysis/reconciliation.jsonl in the pilot's consensus format, which second_tier_gold.py reads."""
    scen = {s["fact_id"]: s for s in rows(INT + "facts.jsonl")}
    name = {"T1": "must_update_T1", "T2": "must_update_T2"}
    out = []
    for r in rows(INT + "analysis/reconciliation.jsonl"):
        assert set(r["labels"]) == {"judge_a", "judge_b"}, "both judges must have answered every unit"
        la, lb = (name.get(r["labels"][j], r["labels"][j]) for j in ("judge_a", "judge_b"))
        status = "mixed_role_requires_adjudication" if r["mixed_roles"] else "disagreement_requires_review" if la != lb else "agreed_" + la
        out.append({"fact_id": r["fact_id"], "base_fact_id": scen[r["fact_id"]]["base_fact_id"], "population": "primary", "unit_id": r["unit_id"],
                    "status": status, "judge_a": la, "judge_b": lb, "mixed_role_any": r["mixed_roles"], "t2_text": r["t2_text"],
                    "provisional": True, "human_validated": False, "ground_truth": False})
    write(INT + "private_agreement/provisional_consensus.jsonl", out)
    print(json.dumps(dict(collections.Counter(o["status"] for o in out))))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--graph-repo", required=True)
    sub.add_parser("check")
    i = sub.add_parser("import")
    i.add_argument("--judge", required=True, choices=["judge_a", "judge_b"])
    i.add_argument("--model", required=True)
    sub.add_parser("analyze")
    sub.add_parser("consensus")
    args = ap.parse_args()
    if args.cmd != "build":
        use_main()
    {"build": build, "check": check, "import": v2.import_, "analyze": v2.analyze, "consensus": consensus}[args.cmd](args)
