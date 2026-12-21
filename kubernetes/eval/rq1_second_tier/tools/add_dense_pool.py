"""Add pool P2_dense (Qwen3-Embedding-8B by default) to candidates.jsonl.

Run from the kms-dataset root, on a machine with the model:
    pip install "sentence-transformers>=2.7" "transformers>=4.51"
    python kubernetes/eval/rq1_second_tier/tools/add_dense_pool.py --model Qwen/Qwen3-Embedding-8B

Query = the same text as P1 (statement + new value + changed lines of the superseding trigger).
Qwen3-Embedding: queries get the instruction prefix "Instruct: <QUERY_TASK>\nQuery:", units get no prefix.
e5 models: "query: " / "passage: ". Cosine similarity, top 15.
Run after build_pool.py (which rewrites candidates.jsonl with P0-P4 only), before or after add_graph_pool.py.
Rows already in candidates.jsonl get a P2 entry in pool_sources; new units get new rows.
display_order is reshuffled per fact (seed 20261221) because no annotation has started.
Re-running replaces earlier P2 entries. Embeddings are cached in .cache/ next to this script.
"""
import argparse, json, os, random, sys, hashlib
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import LEAF, SEED, ROOT, norm, changed_lines  # noqa: E402

K = 15
QUERY_TASK = ("Given a fact in technical documentation that has changed, retrieve documentation passages "
              "whose content relies on this fact")

def prefixes(name):
    if "e5" in name.lower():
        return "query: ", "passage: "
    return f"Instruct: {QUERY_TASK}\nQuery:", ""

def encoder(name, batch):
    if name == "fake":  # for testing the merge logic only
        def enc(texts, prefix):
            out = np.array([[int(hashlib.md5((prefix + t).encode()).hexdigest()[i:i + 2], 16) for i in range(0, 32, 2)]
                            for t in texts], dtype="float32")
            return out / np.linalg.norm(out, axis=1, keepdims=True)
        return enc
    import torch
    from sentence_transformers import SentenceTransformer
    kw = {"torch_dtype": torch.float16} if (torch.cuda.is_available() or torch.backends.mps.is_available()) else {}
    m = SentenceTransformer(name, model_kwargs=kw, tokenizer_kwargs={"padding_side": "left"})
    def enc(texts, prefix):
        return m.encode([prefix + t for t in texts], batch_size=batch, normalize_embeddings=True,
                        show_progress_bar=True, convert_to_numpy=True).astype("float32")
    return enc

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="Qwen/Qwen3-Embedding-8B")
    ap.add_argument("--batch", type=int, default=4)
    ap.add_argument("--max-chars", type=int, default=2000)
    a = ap.parse_args()
    units = [json.loads(l) for l in open("data/processed/k8s/units.jsonl", encoding="utf-8")]
    byid = {u["unit_id"]: u for u in units}
    leaves = [u for u in units if u["unit_type"] in LEAF]
    enc = encoder(a.model, a.batch)
    qpre, ppre = prefixes(a.model)
    cache_dir = os.path.join(os.path.dirname(__file__), ".cache")
    os.makedirs(cache_dir, exist_ok=True)
    tag = a.model.replace("/", "__")
    cache = os.path.join(cache_dir, f"leaves_{tag}_{len(leaves)}.npy")
    if os.path.exists(cache) and a.model != "fake":
        P = np.load(cache)
    else:
        P = enc([u["text"][: a.max_chars] for u in leaves], ppre)
        if a.model != "fake":
            np.save(cache, P)
    index = {e["event_id"]: e for e in map(json.loads, open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8"))}
    facts = [json.loads(l) for l in open(ROOT + "facts.jsonl", encoding="utf-8")]
    rows = [json.loads(l) for l in open(ROOT + "candidates.jsonl", encoding="utf-8")]
    for r in rows:  # drop earlier P2 entries
        r["pool_sources"] = [s for s in r["pool_sources"] if s["pool"] != "P2_dense"]
    rows = [r for r in rows if r["pool_sources"]]
    by_fact = {}
    for r in rows:
        by_fact.setdefault(r["fact_id"], {})[r["unit_id"]] = r
    queries = []
    for f in facts:
        diff = ""
        for eid in f["event_ids"]:
            ev = index[eid]
            if ev["upload_as"] == "existing_knowledge_update":
                x = json.load(open("kubernetes/eval/" + ev["folder"] + "/expected.json", encoding="utf-8"))
                diff = changed_lines(ev["folder"], x["document_path_in_kb"])
        queries.append((f["statement"] + " " + f["new_value"] + " " + diff)[: a.max_chars])
    Q = enc(queries, qpre)
    S = Q @ P.T
    added = new = 0
    for f, s in zip(facts, S):
        ov = norm(f["old_value"])
        cur = by_fact.setdefault(f["fact_id"], {})
        for rank, i in enumerate(np.argsort(-s)[:K], 1):
            uid = leaves[i]["unit_id"]
            src = {"pool": "P2_dense", "rank": rank, "score": round(float(s[i]), 4), "model": a.model}
            if uid not in cur:
                u = byid[uid]
                cur[uid] = {"fact_id": f["fact_id"], "unit_id": uid, "doc_id": u["doc_id"], "unit_type": u["unit_type"],
                            "content_hash": u["content_hash"], "in_old_gold": False,
                            "contains_old_value": ov in norm(u["text"] + " " + (u.get("raw_text") or "")),
                            "pool_sources": [], "display_order": None, "pool_version": None}
                new += 1
            cur[uid]["pool_sources"].append(src)
            added += 1
    rng = random.Random(SEED)
    from add_graph_pool import pool_version
    version = pool_version([r for f in facts for r in by_fact[f["fact_id"]].values()])
    with open(ROOT + "candidates.jsonl", "w", encoding="utf-8", newline="\n") as out:
        for f in facts:
            cur = list(by_fact[f["fact_id"]].values())
            order = list(range(1, len(cur) + 1))
            rng.shuffle(order)
            for r, o in zip(cur, order):
                r["display_order"], r["pool_version"] = o, version
                out.write(json.dumps(r, ensure_ascii=False) + "\n")
    sizes = sorted(len(v) for v in by_fact.values())
    print(f"P2 entries {added}, new units {new}, candidates {sum(sizes)}, per fact median {sizes[len(sizes)//2]} max {sizes[-1]}")

if __name__ == "__main__":
    main()
