"""Copy one pool's entries from another candidates file into candidates.jsonl.

Use when a pool was computed on another machine against an older candidates.jsonl
(for example P2_dense, which needs a GPU). Only facts in the current facts.jsonl are taken;
facts without entries in the source file are listed so the pool can be run for them.
    python kubernetes/eval/rq1_second_tier/tools/import_pool.py --source OTHER.jsonl --pool P2_dense
Earlier entries of that pool are replaced. display_order is reshuffled per fact (seed 20261221).
"""
import argparse, collections, json, os, random, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import SEED, ROOT, norm  # noqa: E402
from add_graph_pool import pool_version  # noqa: E402

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--pool", required=True)
    a = ap.parse_args()
    units = {u["unit_id"]: u for u in map(json.loads, open("data/processed/k8s/units.jsonl", encoding="utf-8"))}
    facts = [json.loads(l) for l in open(ROOT + "facts.jsonl", encoding="utf-8")]
    fids = {f["fact_id"] for f in facts}
    rows = [json.loads(l) for l in open(ROOT + "candidates.jsonl", encoding="utf-8")]
    for r in rows:
        r["pool_sources"] = [s for s in r["pool_sources"] if s["pool"] != a.pool]
    by_fact = collections.defaultdict(dict)
    for r in rows:
        if r["pool_sources"]:
            by_fact[r["fact_id"]][r["unit_id"]] = r
    got, new = collections.Counter(), 0
    for l in open(a.source, encoding="utf-8"):
        src = json.loads(l)
        if src["fact_id"] not in fids:
            continue
        for s in src["pool_sources"]:
            if s["pool"] != a.pool:
                continue
            cur = by_fact[src["fact_id"]]
            if src["unit_id"] not in cur:
                u = units[src["unit_id"]]
                f = next(f for f in facts if f["fact_id"] == src["fact_id"])
                cur[src["unit_id"]] = {"fact_id": f["fact_id"], "unit_id": u["unit_id"], "doc_id": u["doc_id"],
                                       "unit_type": u["unit_type"], "content_hash": u["content_hash"], "in_old_gold": False,
                                       "contains_old_value": norm(f["old_value"]) in norm(u["text"] + " " + (u.get("raw_text") or "")),
                                       "pool_sources": [], "display_order": None, "pool_version": None}
                new += 1
            cur[src["unit_id"]]["pool_sources"].append(s)
            got[src["fact_id"]] += 1
    rng = random.Random(SEED)
    version = pool_version([r for f in facts for r in by_fact[f["fact_id"]].values()])
    with open(ROOT + "candidates.jsonl", "w", encoding="utf-8", newline="\n") as out:
        for f in facts:
            cur = list(by_fact[f["fact_id"]].values())
            order = list(range(1, len(cur) + 1))
            rng.shuffle(order)
            for r, o in zip(cur, order):
                r["display_order"], r["pool_version"] = o, version
                out.write(json.dumps(r, ensure_ascii=False) + "\n")
    missing = sorted(f["fact_id"] for f in facts if not got[f["fact_id"]])
    sizes = sorted(len(by_fact[f["fact_id"]]) for f in facts)
    print(f"{a.pool}: {sum(got.values())} entries for {len(got)} facts, {new} new units; facts without it: {missing}; "
          f"candidates {sum(sizes)}, median {sizes[len(sizes) // 2]}; version {version}")

if __name__ == "__main__":
    main()
