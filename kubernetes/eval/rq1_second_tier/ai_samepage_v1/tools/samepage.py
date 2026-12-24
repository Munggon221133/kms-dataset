"""Same-page round: both AI judges label every leaf unit, not judged before, of each page that holds an agreed T1 unit.

Why: the earlier pools (BM25, dense, ...) reach a T2 unit mostly when retrieval already finds it. This pool does not
depend on retrieval, so "T2 on the same page as T1" is labelled completely for the 70 facts that have labels.
DEV facts (ai_pilot_v2, primary scenarios) come first and get the low batch numbers; TEST facts (ai_main_v1) follow.
Built with the pilot's code, rubric, batch format and Judge B instruction, unchanged. Run from the kms-dataset root:
    samepage.py build        candidates and blinded batches; refuses to overwrite a frozen build
    samepage.py check        the frozen package is intact and blinded
    samepage.py import --judge judge_a --model claude-opus-5-6
    samepage.py analyze
    samepage.py consensus    agreed labels per unit -> internal/private_agreement/
Judge B: tools/judge_b.py. The labels are provisional: agreement of two models, never accuracy.
"""
import argparse, collections, json, os, random, shutil, sys, time

BASE = "kubernetes/eval/rq1_second_tier/"
OUT = BASE + "ai_samepage_v1/"
INT = OUT + "internal/"
SOURCES = {"dev": BASE + "ai_pilot_v2/internal/", "test": BASE + "ai_main_v1/internal/"}
POOL = "P13_same_page"
T1 = "agreed_must_update_T1"
sys.dont_write_bytecode = True
sys.path[:0] = [BASE + "ai_main_v1/tools"]
import main  # noqa: E402  (the main round's tool: brings v2, build_pool and build_annotation_tool onto the path)
from main import build_annotation_tool, build_pool, norm, rows, v2, write, LEAF, SEED  # noqa: E402


def select(consensus, leaves_of, doc_of):
    """fact -> leaf units to judge: every leaf of a page with an agreed T1 unit that the fact's judges have not seen."""
    seen, pages = collections.defaultdict(set), collections.defaultdict(set)
    for r in consensus:
        seen[r["fact_id"]].add(r["unit_id"])
        if r["status"] == T1:
            pages[r["fact_id"]].add(doc_of[r["unit_id"]])
    return {f: [u for d in sorted(ds) for u in leaves_of[d] if u not in seen[f]] for f, ds in sorted(pages.items())}


def build(a):
    if os.path.exists(INT + "manifest.json"):
        sys.exit("the same-page round is frozen: internal/manifest.json exists")
    byid = v2.load_units()
    doc_of = {u: x["doc_id"] for u, x in byid.items()}
    leaves_of = collections.defaultdict(list)
    for u, x in byid.items():
        if x["unit_type"] in LEAF:
            leaves_of[x["doc_id"]].append(u)
    scen, cand, sources = [], [], {}
    for split, src in SOURCES.items():
        facts = {f["fact_id"]: f for f in rows(src + "facts.jsonl") if f["priority"] == "primary"}
        assert all(f["split"] == split for f in facts.values()), f"{src} is not all {split}"
        cons = [r for r in rows(src + "private_agreement/provisional_consensus.jsonl") if r["population"] == "primary"]
        for fid, units in select(cons, leaves_of, doc_of).items():
            if not units:
                continue
            f = facts[fid]
            scen.append({**f, "phase": "samepage"})
            order = list(range(1, len(units) + 1))
            random.Random(f"{SEED}-samepage-order-{fid}").shuffle(order)
            ov = norm(f["old_value"])
            cand += [{"fact_id": fid, "unit_id": u, "doc_id": doc_of[u], "unit_type": byid[u]["unit_type"],
                      "content_hash": byid[u]["content_hash"], "in_old_gold": False, "pool_sources": [{"pool": POOL}],
                      "lexical": "exact" if ov in norm(v2.plain(byid[u])) else None, "base_fact_id": f["base_fact_id"],
                      "display_order": o, "pool_version": "ai-samepage-v1"} for u, o in zip(units, order)]
        for p in ("facts.jsonl", "private_agreement/provisional_consensus.jsonl"):
            sources[src + p] = v2.file_sha(src + p)
    os.makedirs(INT, exist_ok=True)
    shutil.copy(BASE + "ai_pilot_v2/internal/llm_annotator_v2.md", INT + "llm_annotator_v2.md")  # the same rubric, byte for byte
    write(INT + "facts.jsonl", scen)
    write(INT + "candidates.jsonl", cand)
    build_pool.ROOT = build_annotation_tool.ROOT = v2.INT = INT
    data, _, _ = build_annotation_tool.load_phase("samepage")
    by = {s["fact_id"]: s for s in scen}
    for f in data:
        f.update(diff=by[f["fact_id"]]["evidence"], trigger_doc="", event_types=[])
    assert [f["fact_id"] for f in data] == [s["fact_id"] for s in scen] and all(f["items"] for f in data)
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
    split = {s["fact_id"]: s["split"] for s in scen}
    v2.dump(INT + "manifest.json", {
        "round": "ai_samepage_v1", "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seed": SEED,
        "scenarios": [s["fact_id"] for s in scen], "candidates": len(cand), "batches": len(man), "prompt_version": v2.VERSION,
        "pools": {POOL: len(cand)},
        "by_split": {sp: {"facts": sum(v == sp for v in split.values()), "units": sum(split[c["fact_id"]] == sp for c in cand),
                          "batches": sorted(n for n, m in man.items() if split[m["fact_id"]] == sp)} for sp in SOURCES},
        "sha256": {d: v2.file_sha(OUT + d) for d in files},
        "source_sha256": {**sources, "data/processed/k8s/units.jsonl": v2.file_sha("data/processed/k8s/units.jsonl")}})
    print(json.dumps({"scenarios": len(scen), "candidates": len(cand), "batches": len(man)}))


def use():
    """Point the pilot's code at this folder; its import, analysis and Judge B runner read these names."""
    v2.OUT, v2.INT, v2.PKG, v2.EXPORT = OUT, INT, OUT + "packages/", OUT + "judge_b_blind_export/"
    v2.BATCHES = {"judge_a": OUT + "packages/judge_a/batches/", "judge_b": OUT + "judge_b_blind_export/batches/"}
    main.INT = INT  # main.consensus reads and writes under INT


def check(a=None):
    """The frozen package is intact, the same for both judges, new units only, and shows no judge where a unit came from."""
    with open(INT + "manifest.json", encoding="utf-8") as fh:
        man = json.load(fh)
    for d, h in {**{OUT + d: h for d, h in man["sha256"].items()}, **man["source_sha256"]}.items():
        assert v2.file_sha(d) == h, f"{d} changed after freezing"
    with open(INT + "batches_r1.json", encoding="utf-8") as fh:
        batches = json.load(fh)
    cand = {(c["fact_id"], c["unit_id"]): c for c in rows(INT + "candidates.jsonl")}
    seen = [(m["fact_id"], u) for m in batches.values() for u in m["unit_ids"]]
    assert sorted(seen) == sorted(cand) and len(set(seen)) == len(seen), "batches and candidates differ"
    old = {(r["fact_id"], r["unit_id"]) for src in SOURCES.values() for r in rows(src + "private_agreement/provisional_consensus.jsonl")}
    assert not old & set(cand), "a unit was already judged in an earlier round"
    for name, m in batches.items():
        a_, b_ = (OUT + f + name + ".md" for f in ("packages/judge_a/batches/", "judge_b_blind_export/batches/"))
        assert v2.file_sha(a_) == v2.file_sha(b_) == m["sha256"], f"{name} was edited after freezing"
        with open(a_, encoding="utf-8") as fh:
            text = fh.read()
        assert not [h for h in (POOL, "pool_sources", "in_old_gold", "same_page") if h in text], f"{name} shows a pool name"
    print(json.dumps({"ok": True, "scenarios": len(man["scenarios"]), "units": len(seen), "batches": len(batches),
                      "by_split": {k: {"facts": v["facts"], "units": v["units"], "batches": len(v["batches"])} for k, v in man["by_split"].items()}}))


def _selftest():
    cons = [{"fact_id": "f", "unit_id": "d1#a", "status": T1}, {"fact_id": "f", "unit_id": "d2#x", "status": "agreed_not_affected"},
            {"fact_id": "g", "unit_id": "d1#b", "status": "agreed_must_update_T2"}]
    leaves = {"d1": ["d1#a", "d1#b", "d1#c"], "d2": ["d2#x", "d2#y"]}
    doc = {u: u.split("#")[0] for us in leaves.values() for u in us}
    # only the T1 page, without the unit already judged; a fact with no T1 gets nothing
    assert select(cons, leaves, doc) == {"f": ["d1#b", "d1#c"]}
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("build", "check", "analyze", "consensus", "selftest"):
        sub.add_parser(c)
    i = sub.add_parser("import")
    i.add_argument("--judge", required=True, choices=["judge_a", "judge_b"])
    i.add_argument("--model", required=True)
    args = ap.parse_args()
    if args.cmd not in ("build", "selftest"):
        use()
    {"build": build, "check": check, "import": v2.import_, "analyze": v2.analyze, "consensus": main.consensus,
     "selftest": lambda a: _selftest()}[args.cmd](args)
