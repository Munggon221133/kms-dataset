"""Extension round (TEST): the 30 test facts that the main round did not sample, superseding value.

Pools as in ai_main_v1 (P0 old gold, P1 BM25, P2 dense, P3 entity, P4 local context, P6 graph, P7 changed units,
P8 RELATED, P10 random, P11 literal), computed by the same tools into pool/ of this folder, plus P13: every other leaf
unit of a page that holds a must_flag unit of the old gold, so that a T2 unit on the page of a T1 unit is labelled
whether or not retrieval finds it. The conflicting values of these facts are a later round (ai_test_ext_conflict_v1).
Run from the kms-dataset root:
    ext.py pools --graph-repo ../agentic-knowledge-management   facts and pools -> pool/ (loads the embedding model)
    ext.py build --graph-repo ../agentic-knowledge-management   candidates and blinded batches; refuses to overwrite
    ext.py check | import --judge judge_a --model claude-opus-5-6 | analyze | consensus
Labels are provisional: agreement of models, never accuracy.
"""
import argparse, collections, json, os, sys

BASE = "kubernetes/eval/rq1_second_tier/"
OUT = BASE + "ai_test_ext_v1/"
POOL = OUT + "pool/"
SAME_PAGE = "P13_same_page"
sys.dont_write_bytecode = True
sys.path[:0] = [BASE + "ai_conflict_v1/tools"]
import conflict  # noqa: E402  (brings main, v2 and the pool tools onto the path)
from conflict import main, norm, rows, v2, write  # noqa: E402
from main import build_pool, LEAF  # noqa: E402


def new_facts():
    """The synthetic TEST facts that facts.jsonl does not hold, as select_facts.py writes a fact."""
    have = {f["fact_id"] for f in rows(BASE + "facts.jsonl")}
    target = {t["fact_id"].removeprefix("fact-"): t for t in rows("data/interim/target_facts.jsonl")}
    by = collections.defaultdict(list)
    for e in rows("kubernetes/eval/incoming_documents/index.jsonl"):
        if e["source"] == "synthetic" and e["split"] == "test":
            by[e["event_id"].split("-")[1]].append(e)
    out = []
    for fid in sorted(set(by) - have):
        expected = []
        for e in sorted(by[fid], key=lambda e: e["event_id"]):
            with open("kubernetes/eval/" + e["folder"] + "/expected.json", encoding="utf-8") as fh:
                expected.append(json.load(fh))
        fact = next(x["fact"] for x in expected if x.get("fact"))
        out.append({"fact_id": fid, "statement": fact["statement"], "old_value": fact["old_value"],
                    "new_value": next((x["fact"]["new_value"] for x in expected if x["expected_classification"] != "additive"), fact["new_value"]),
                    "fact_type": target[fid]["fact_type"], "stratum": target[fid]["fact_type"], "sampling_weight": 1.0,
                    "phase": "ext", "split": "test", "event_ids": [x["event_id"] for x in expected],
                    "contributor_process": str(target[fid]["contributor_process"]) == "True", "source": "synthetic",
                    "guideline_version": "0.2"})
    return out


def pools(a):
    """facts.jsonl and candidates.jsonl with P0-P4 and P6, by the tools of ../tools pointed at pool/."""
    if os.path.exists(POOL + "candidates.jsonl"):
        sys.exit("pool/candidates.jsonl exists")
    import add_dense_pool, add_graph_pool
    write(POOL + "facts.jsonl", new_facts())
    for tool, argv in ((build_pool, ["--facts", POOL + "facts.jsonl", "--out", POOL + "candidates.jsonl"]), (add_dense_pool, []), (add_graph_pool, [])):
        tool.ROOT, sys.argv = POOL, [tool.__name__, *argv]
        tool.main()


def same_page(must_flag, leaves_of, doc_of, pooled):
    """Leaf units of the pages of the must_flag units that no other pool holds."""
    return [u for d in sorted({doc_of[m] for m in must_flag if m in doc_of}) for u in leaves_of[d] if u not in pooled]


def build(a):
    index = {e["event_id"]: e for e in rows("kubernetes/eval/incoming_documents/index.jsonl")}
    facts = rows(POOL + "facts.jsonl")
    skipped = [f["fact_id"] for f in facts if all(index[e]["expected_classification"] == "additive" for e in f["event_ids"])]
    print("no value-changing event, left out:", skipped)  # nothing in the knowledge base has to change for these
    facts = [f for f in facts if f["fact_id"] not in skipped]
    main.BASE = POOL  # main.pools reads BASE + "candidates.jsonl"
    try:
        pool, literal, rel_sha = main.pools(facts, index, a.graph_repo)
    finally:
        main.BASE = BASE
    scen = main.primary(facts, index)
    byid = v2.load_units()
    doc_of = {u: x["doc_id"] for u, x in byid.items()}
    leaves_of = collections.defaultdict(list)
    for u, x in byid.items():
        if x["unit_type"] in LEAF:
            leaves_of[x["doc_id"]].append(u)
    cand = []
    for s in scen:
        cur = pool[s["base_fact_id"]]
        must = set()
        for e in s["event_ids"]:
            with open("kubernetes/eval/" + index[e]["folder"] + "/expected.json", encoding="utf-8") as fh:
                must |= set(json.load(fh).get("must_flag_units", []))
        ov = norm(s["old_value"])
        cand += [{**c, "lexical": "exact" if ov in norm(v2.plain(byid[c["unit_id"]])) else None, "fact_id": s["fact_id"],
                  "base_fact_id": s["base_fact_id"]} for _, c in sorted(cur.items())]
        cand += [conflict.candidate(byid, s, u, SAME_PAGE) for u in same_page(must, leaves_of, doc_of, cur)]
    os.makedirs(OUT + "internal", exist_ok=True)
    write(OUT + "internal/literal_coverage.jsonl", literal)
    conflict.freeze(OUT, "ai_test_ext_v1", scen, cand, [POOL + "facts.jsonl", POOL + "candidates.jsonl"],
                    {"related": {"sha256": rel_sha, "criterion": "top_k:5", "run": "exp-impact-01"}})


def _selftest():
    leaves = {"d1": ["d1#a", "d1#b", "d1#c"], "d2": ["d2#x"]}
    doc = {u: u.split("#")[0] for us in leaves.values() for u in us}
    # the page of the must_flag unit only, without what another pool already holds; an unknown unit id is skipped
    assert same_page({"d1#a", "gone#z"}, leaves, doc, {"d1#a": 1, "d1#c": 1}) == ["d1#b"]
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("check", "analyze", "consensus", "selftest"):
        sub.add_parser(c)
    for c in ("pools", "build"):
        sub.add_parser(c).add_argument("--graph-repo", required=True)
    i = sub.add_parser("import")
    i.add_argument("--judge", required=True, choices=["judge_a", "judge_b"])
    i.add_argument("--model", required=True)
    args = ap.parse_args()
    if args.cmd in ("check", "import", "analyze", "consensus"):
        conflict.use(OUT)
    {"pools": pools, "build": build, "check": lambda a: conflict.check_round(OUT), "import": v2.import_, "analyze": v2.analyze,
     "consensus": main.consensus, "selftest": lambda a: _selftest()}[args.cmd](args)
