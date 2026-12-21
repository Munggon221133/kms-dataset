"""Build candidate pools P0-P4 for the RQ1 second-tier gold set (no LLM, no network).

Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/tools/build_pool.py
Reads facts.jsonl, writes candidates.jsonl (one line per fact x unit).

P0 old_gold      every unit listed in the old expected.json files of the fact's events
P1 bm25          BM25 over leaf units; query = fact statement + new value + changed lines of the trigger
P3 entity        BM25 with the old value removed from the query, over units that do NOT contain the old value
P4 local_context units within +-3 of an old-gold unit in the same section, plus code blocks in that section
P2 dense, P5 LLM rerank, P6 graph and P7 human search are added later by other tools.
"""
import json, math, re, random, difflib, collections

K = 15
SEED = 20261221
POOL_VERSION = "pool-v0-P0-P1-P3-P4"
ROOT = "kubernetes/eval/rq1_second_tier/"
LEAF = {"paragraph", "list", "table", "code_block"}
STOP = set("the a an of to in and or is are be for on with by as that this it its from at not can when which if into than then there these those was were has have will would should may you your".split())

def norm(s):
    return re.sub(r"[`*_]", "", s.lower())

def toks(s):
    return [t for t in re.findall(r"[a-z0-9][a-z0-9.\-/]*[a-z0-9]|[a-z0-9]", norm(s)) if t not in STOP]

class BM25:
    def __init__(self, docs, k1=1.2, b=0.75):
        self.tf = [collections.Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = sum(self.len) / len(docs)
        df = collections.Counter(t for d in self.tf for t in d)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self.k1, self.b = k1, b
    def scores(self, q, allowed=None):
        q = set(q)
        out = []
        for i, tf in enumerate(self.tf):
            if allowed is not None and i not in allowed:
                continue
            s = 0.0
            for t in q:
                f = tf.get(t)
                if f:
                    s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
            if s > 0:
                out.append((s, i))
        out.sort(reverse=True)
        return out

def changed_lines(event_folder, kb_path):
    try:
        new = open("kubernetes/eval/" + event_folder + "/document.md", encoding="utf-8").read().splitlines()
        old = open(kb_path, encoding="utf-8").read().splitlines()
    except FileNotFoundError:
        return ""
    return "\n".join(l[2:] for l in difflib.ndiff(old, new) if l.startswith("+ "))

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--facts", default=ROOT + "facts.jsonl")
    ap.add_argument("--out", default=ROOT + "candidates.jsonl")
    args = ap.parse_args()
    units = [json.loads(l) for l in open("data/processed/k8s/units.jsonl", encoding="utf-8")]
    byid = {u["unit_id"]: u for u in units}
    leaves = [u for u in units if u["unit_type"] in LEAF]
    texts = [norm(u["text"] + " " + (u.get("raw_text") or "")) for u in leaves]
    bm = BM25([toks(t) for t in texts])
    idx = {u["unit_id"]: i for i, u in enumerate(leaves)}
    children = collections.defaultdict(list)
    for u in units:
        if u.get("parent_id"):
            children[u["parent_id"]].append(u)
    for v in children.values():
        v.sort(key=lambda u: u["order"])
    index = {e["event_id"]: e for e in map(json.loads, open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8"))}
    facts = [json.loads(l) for l in open(args.facts, encoding="utf-8")]
    rng = random.Random(SEED)
    out = open(args.out, "w", encoding="utf-8", newline="\n")
    stats = []
    for f in facts:
        pool = collections.OrderedDict()
        def add(uid, src):
            pool.setdefault(uid, []).append(src)
        old_gold, diff = set(), ""
        for eid in f["event_ids"]:
            ev = index[eid]
            x = json.load(open("kubernetes/eval/" + ev["folder"] + "/expected.json", encoding="utf-8"))
            old_gold |= set(x.get("must_flag_units", [])) | set(x.get("related_units_not_to_change", []))
            if ev["upload_as"] == "existing_knowledge_update":
                diff = changed_lines(ev["folder"], x["document_path_in_kb"])
        old_gold = {u for u in old_gold if u in byid}
        for r, u in enumerate(sorted(old_gold)):
            add(u, {"pool": "P0_old_gold"})
        # P1
        q1 = toks(f["statement"] + " " + f["new_value"] + " " + diff)
        for r, (s, i) in enumerate(bm.scores(q1)[:K], 1):
            add(leaves[i]["unit_id"], {"pool": "P1_bm25", "rank": r, "score": round(s, 3)})
        # P3
        ov = norm(f["old_value"])
        q3 = [t for t in toks(f["statement"]) if t not in set(toks(f["old_value"]))]
        allowed = {i for i, t in enumerate(texts) if ov not in t}
        for r, (s, i) in enumerate(bm.scores(q3, allowed)[:K], 1):
            add(leaves[i]["unit_id"], {"pool": "P3_entity", "rank": r, "score": round(s, 3)})
        # P4
        near = []
        for g in old_gold:
            sib = children.get(byid[g].get("parent_id"), [])
            pos = next((k for k, u in enumerate(sib) if u["unit_id"] == g), None)
            if pos is None:
                continue
            for k, u in enumerate(sib):
                if u["unit_id"] == g or u["unit_type"] not in LEAF:
                    continue
                d = abs(k - pos)
                if d <= 3 or u["unit_type"] == "code_block":
                    near.append((d, u["unit_id"]))
        seen = set()
        for d, uid in sorted(near):
            if uid in seen or uid in old_gold:
                continue
            seen.add(uid)
            if len(seen) > K:
                break
            add(uid, {"pool": "P4_local_context", "rank": len(seen), "distance": d})
        uids = list(pool)
        order = list(range(1, len(uids) + 1))
        rng.shuffle(order)
        for uid, o in zip(uids, order):
            u = byid[uid]
            out.write(json.dumps({
                "fact_id": f["fact_id"], "unit_id": uid, "doc_id": u["doc_id"], "unit_type": u["unit_type"],
                "content_hash": u["content_hash"], "in_old_gold": uid in old_gold,
                "contains_old_value": ov in norm(u["text"] + " " + (u.get("raw_text") or "")),
                "pool_sources": pool[uid], "display_order": o, "pool_version": POOL_VERSION,
            }, ensure_ascii=False) + "\n")
        stats.append((f["phase"], f["fact_id"], len(old_gold), len(uids)))
    out.close()
    sizes = [s[3] for s in stats]
    print("facts", len(stats), "candidates", sum(sizes), "per fact min/median/max",
          min(sizes), sorted(sizes)[len(sizes) // 2], max(sizes))

if __name__ == "__main__":
    main()
