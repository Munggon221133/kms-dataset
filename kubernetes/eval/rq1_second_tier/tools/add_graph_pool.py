"""Add pool P6_graph to candidates.jsonl: neighbours of the old-gold units in the document graph.

Run from the kms-dataset root, after build_pool.py (and add_dense_pool.py if used):
    python kubernetes/eval/rq1_second_tier/tools/add_graph_pool.py [--edges FILE] [--types REFERENCES,DEPENDS]

Seeds: the fact's old-gold units, their section/document ancestors, and the page edited by the
superseding event. A leaf unit is a candidate when an edge of the chosen types links it to a seed,
in either direction; an edge to a section or document reaches its leaf units (nearest first).
Score = number of distinct seeds reached; top 15 per fact. Edges default to
data/processed/k8s/edges.jsonl, which has REFERENCES only; pass a file with DEPENDS edges
(same JSONL format: source, target, edge_type) to include them.
Re-running replaces earlier P6 entries. display_order is reshuffled per fact (seed 20261221).
"""
import argparse, collections, json, os, random, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import LEAF, SEED, ROOT, norm  # noqa: E402

K = 15
POOL = "P6_graph"

def pool_version(rows):
    pools = sorted({s["pool"].split("_")[0] for r in rows for s in r["pool_sources"]} - {"P7"})
    return "pool-" + "-".join(pools)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--edges", default="data/processed/k8s/edges.jsonl")
    ap.add_argument("--types", default="REFERENCES,DEPENDS")
    a = ap.parse_args()
    types = set(a.types.split(","))
    units = [json.loads(l) for l in open("data/processed/k8s/units.jsonl", encoding="utf-8")]
    byid = {u["unit_id"]: u for u in units}
    kids = collections.defaultdict(list)
    for u in units:
        if u.get("parent_id"):
            kids[u["parent_id"]].append(u)
    for v in kids.values():
        v.sort(key=lambda u: u["order"])
    def leaves_under(uid):
        u = byid.get(uid)
        if u is None:
            return []
        if u["unit_type"] in LEAF:
            return [uid]
        out = []
        for c in kids.get(uid, []):
            out += leaves_under(c["unit_id"])
        return out
    def ancestors(uid):
        out, p = [], byid[uid].get("parent_id")
        while p:
            out.append(p)
            p = byid[p].get("parent_id")
        return out
    nbr = collections.defaultdict(set)
    n_edges = collections.Counter()
    for l in open(a.edges, encoding="utf-8"):
        e = json.loads(l)
        if e["edge_type"] in types and e["source"] in byid and e["target"] in byid:
            nbr[e["source"]].add(e["target"])
            nbr[e["target"]].add(e["source"])
            n_edges[e["edge_type"]] += 1
    index = {e["event_id"]: e for e in map(json.loads, open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8"))}
    facts = [json.loads(l) for l in open(ROOT + "facts.jsonl", encoding="utf-8")]
    rows = [json.loads(l) for l in open(ROOT + "candidates.jsonl", encoding="utf-8")]
    for r in rows:
        r["pool_sources"] = [s for s in r["pool_sources"] if s["pool"] != POOL]
    rows = [r for r in rows if r["pool_sources"]]
    by_fact = collections.defaultdict(dict)
    for r in rows:
        by_fact[r["fact_id"]][r["unit_id"]] = r
    added = new = 0
    for f in facts:
        cur = by_fact[f["fact_id"]]
        gold = [u for u, r in cur.items() if r["in_old_gold"]]
        seeds = set(gold) | {x for g in gold for x in ancestors(g)}
        for eid in f["event_ids"]:
            ev = index[eid]
            if ev["upload_as"] == "existing_knowledge_update":
                x = json.load(open("kubernetes/eval/" + ev["folder"] + "/expected.json", encoding="utf-8"))
                doc = x["document_path_in_kb"].replace("kubernetes/docs/", "content/en/docs/")
                if doc in byid:
                    seeds.add(doc)
                    seeds |= {u["unit_id"] for u in units if u["doc_id"] == doc}
        score = collections.Counter()
        first = {}
        for s in seeds:
            for t in nbr.get(s, ()):
                for k, leaf in enumerate(leaves_under(t)):
                    if leaf in seeds or leaf in gold:
                        continue
                    score[leaf] += 1
                    first[leaf] = min(first.get(leaf, 10**9), k)
        ranked = sorted(score, key=lambda u: (-score[u], first[u], u))[:K]
        ov = norm(f["old_value"])
        for rank, uid in enumerate(ranked, 1):
            if uid not in cur:
                u = byid[uid]
                cur[uid] = {"fact_id": f["fact_id"], "unit_id": uid, "doc_id": u["doc_id"], "unit_type": u["unit_type"],
                            "content_hash": u["content_hash"], "in_old_gold": False,
                            "contains_old_value": ov in norm(u["text"] + " " + (u.get("raw_text") or "")),
                            "pool_sources": [], "display_order": None, "pool_version": None}
                new += 1
            cur[uid]["pool_sources"].append({"pool": POOL, "rank": rank, "score": score[uid],
                                             "edge_types": sorted(types), "edges_file": a.edges})
            added += 1
    rng = random.Random(SEED)
    allrows = [r for f in facts for r in by_fact[f["fact_id"]].values()]
    version = pool_version(allrows)
    with open(ROOT + "candidates.jsonl", "w", encoding="utf-8", newline="\n") as out:
        for f in facts:
            cur = list(by_fact[f["fact_id"]].values())
            order = list(range(1, len(cur) + 1))
            rng.shuffle(order)
            for r, o in zip(cur, order):
                r["display_order"], r["pool_version"] = o, version
                out.write(json.dumps(r, ensure_ascii=False) + "\n")
    sizes = sorted(len(by_fact[f["fact_id"]]) for f in facts)
    print(f"edges used {dict(n_edges)}; P6 entries {added}, new units {new}, facts with no P6 "
          f"{sum(1 for f in facts if not any(s['pool'] == POOL for r in by_fact[f['fact_id']].values() for s in r['pool_sources']))}; "
          f"candidates {sum(sizes)}, per fact median {sizes[len(sizes) // 2]} max {sizes[-1]}; version {version}")

if __name__ == "__main__":
    main()
