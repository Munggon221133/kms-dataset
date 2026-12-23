"""AI pilot v1 on the 10 DEV pilot facts. Run from the kms-dataset root:
    python .../ai_pilot_v1/tools/pilot.py prepare --graph-repo ../agentic-knowledge-management
    python .../ai_pilot_v1/tools/pilot.py tool <chat_batches|llm_annotate|build_annotation_tool|build_gold|compare_llm> [args]
`tool` runs an existing ../tools script with its ROOT moved to this folder, so it sees DEV-only inputs and writes here.
"""
import argparse, collections, hashlib, importlib, json, os, random, subprocess, sys, time

BASE = "kubernetes/eval/rq1_second_tier/"
OUT = BASE + "ai_pilot_v1/"
sys.path.insert(0, BASE + "tools")
sys.dont_write_bytecode = True
import build_pool  # noqa: E402
from build_pool import LEAF, SEED, norm  # noqa: E402

K = 15  # leaf units per fact and pool, the budget of the original pools
DEPENDS_REF = "origin/results/depends-exp-impact-01-partial"
DEPENDS_DIR = "results/exp-impact-01-partial/"
RUBRIC = "llm_annotator_v1+pc1"
CLARIFY = """- If the diff shows another replacement than the "New value" line, use the "New value" line; the old value no longer holds either way.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
"""

def rows(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]

def write(path, items):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        for r in items:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(repo, *a):
    return subprocess.run(["git", "-C", repo, *a], check=True, capture_output=True).stdout

def dev_facts():
    """The 10 pilot facts; stops unless facts.jsonl, index.jsonl and splits.json all say DEV."""
    facts = [f for f in rows(BASE + "facts.jsonl") if f["phase"] == "pilot"]
    assert len(facts) == 10 and all(f["split"] == "dev" for f in facts), "pilot facts are not 10 DEV facts"
    dev = {e["event_id"]: e for e in rows("kubernetes/eval/incoming_documents/index.jsonl") if e["split"] == "dev"}
    with open("kubernetes/eval/splits.json", encoding="utf-8") as fh:
        split_dev = set(json.load(fh)["k8s_synthetic_events"]["dev"])
    for f in facts:
        for e in f["event_ids"]:
            assert e in dev and e in split_dev, f"{e} is not verifiably DEV"
    return facts, dev

def prepare(a):
    if os.path.exists(OUT + "annotation/chat_batches/pilot/manifest.json"):
        sys.exit("already prepared: the candidate pool is frozen")
    facts, dev = dev_facts()
    ids = {f["fact_id"] for f in facts}
    original = [c for c in rows(BASE + "candidates.jsonl") if c["fact_id"] in ids]
    units = rows("data/processed/k8s/units.jsonl")
    byid = {u["unit_id"]: u for u in units}
    leaves = [u["unit_id"] for u in units if u["unit_type"] in LEAF]
    under = collections.defaultdict(list)  # section -> its own leaf units
    for u in leaves:
        under[byid[u]["parent_id"]].append(u)

    pool = {f["fact_id"]: {c["unit_id"]: json.loads(json.dumps(c)) for c in original if c["fact_id"] == f["fact_id"]} for f in facts}
    changed, seeds = {}, {}
    for f in facts:
        fid = f["fact_id"]
        changed[fid] = set()
        for e in f["event_ids"]:
            if dev[e]["upload_as"] != "existing_knowledge_update":
                continue
            folder = "kubernetes/eval/" + dev[e]["folder"]
            with open(folder + "/expected.json", encoding="utf-8") as fh:
                path = json.load(fh)["document_path_in_kb"]
            with open(path, encoding="utf-8") as o, open(folder + "/document.md", encoding="utf-8") as n:
                new = {l.strip() for l in n}
                gone = [l.strip() for l in o if l.strip() not in new and len(l.strip()) >= 15]
            doc = path.replace("kubernetes/docs/", "content/en/docs/")
            changed[fid] |= {u for u in leaves if byid[u]["doc_id"] == doc and any(l in (byid[u].get("raw_text") or "") for l in gone)}
        stated = changed[fid] | {c["unit_id"] for c in original if c["fact_id"] == fid and c["in_old_gold"]}
        seeds[fid] = {byid[u]["parent_id"] for u in stated}

    # same seeds, ranking rule and budget for both graph pools
    out_repo = a.graph_repo + "/output/exp-impact-01/"
    dep_raw = git(a.graph_repo, "show", f"{DEPENDS_REF}:{DEPENDS_DIR}edges_depends_within.jsonl")
    judged = git(a.graph_repo, "show", f"{DEPENDS_REF}:{DEPENDS_DIR}depends_within_judgements.jsonl")
    judged_pages = {json.loads(l)["source"].split("#")[0] for l in judged.splitlines()}
    all_seeds = set().union(*seeds.values())
    nbr = {"P8_related": collections.defaultdict(list), "P9_depends_within": collections.defaultdict(list)}
    rel_sha = hashlib.sha256()
    with open(out_repo + "edges_related.jsonl", "rb") as fh:
        for l in fh:
            rel_sha.update(l)
            e = json.loads(l)
            if e["source"] not in all_seeds and e["target"] not in all_seeds:
                continue
            ranks = [r for r in (e["attrs"]["rank_source"], e["attrs"]["rank_target"]) if r]
            if ranks and min(ranks) <= 5:  # the run's own load criterion, top_k:5
                for s, t in ((e["source"], e["target"]), (e["target"], e["source"])):
                    nbr["P8_related"][s].append((-e["attrs"]["cosine"], t, "undirected"))
    for l in dep_raw.splitlines():
        e = json.loads(l)  # source relies on target: dependents of a seed come first
        nbr["P9_depends_within"][e["target"]].append((0, e["source"], "dependent"))
        nbr["P9_depends_within"][e["source"]].append((1, e["target"], "dependency"))

    def add(f, uid, src):
        cur = pool[f["fact_id"]]
        if uid not in cur:
            u = byid[uid]
            cur[uid] = {"fact_id": f["fact_id"], "unit_id": uid, "doc_id": u["doc_id"], "unit_type": u["unit_type"],
                        "content_hash": u["content_hash"], "in_old_gold": False,
                        "contains_old_value": norm(f["old_value"]) in norm(u["text"] + " " + (u.get("raw_text") or "")),
                        "pool_sources": []}
        cur[uid]["pool_sources"].append(src)

    for f in facts:
        fid = f["fact_id"]
        for u in sorted(changed[fid]):
            add(f, u, {"pool": "P7_changed_units"})
        for name, adj in nbr.items():
            got = []
            for _, sec, role in sorted(x for s in seeds[fid] for x in adj.get(s, [])):
                got += [(u, role) for u in under[sec] if u not in {g for g, _ in got}]
            for rank, (u, role) in enumerate(got[:K], 1):
                add(f, u, {"pool": name, "rank": rank, "role": role})
        rng = random.Random(f"{SEED}-{fid}")
        for u in rng.sample([u for u in leaves if u not in pool[fid]], K):
            add(f, u, {"pool": "P10_random"})
    final = []
    for f in facts:
        cur = sorted(pool[f["fact_id"]].values(), key=lambda c: c["unit_id"])
        order = list(range(1, len(cur) + 1))
        random.Random(f"{SEED}-order-{f['fact_id']}").shuffle(order)
        for c, o in zip(cur, order):
            c["display_order"], c["pool_version"] = o, "ai-pilot-v1"
        final += cur
    write(OUT + "inputs/original_candidates.jsonl", original)
    write(OUT + "facts.jsonl", facts)
    write(OUT + "candidates.jsonl", final)
    gold_pages = {f["fact_id"]: sorted({s.split("#")[0] for s in seeds[f["fact_id"]]}) for f in facts}
    write(OUT + "inputs/depends_coverage.jsonl", [
        {"fact_id": k, "seed_pages": v, "pages_judged_by_g3": [p for p in v if p in judged_pages],
         "seed_sections": len(seeds[k])} for k, v in gold_pages.items()])
    with open(BASE + "prompts/llm_annotator_v1.md", encoding="utf-8") as fh:
        base_prompt = fh.read()
    mark = "- Most units are not_affected."
    assert base_prompt.count(mark) == 1
    prompt = base_prompt.replace(mark, CLARIFY + mark)
    os.makedirs(OUT + "prompts", exist_ok=True)
    with open(OUT + "prompts/llm_annotator_v1.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(prompt)

    def file_sha(p):
        with open(p, "rb") as fh:
            return sha(fh.read())
    manifest = {
        "pilot": "ai_pilot_v1", "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seed": SEED,
        "commits": {"kms-dataset": git(".", "rev-parse", "HEAD").decode().strip(),
                    "agentic-knowledge-management": git(a.graph_repo, "rev-parse", "HEAD").decode().strip(),
                    "frozen_classifier": "c7f1fcc", "depends_snapshot": git(a.graph_repo, "rev-parse", DEPENDS_REF).decode().strip()},
        "facts": sorted(ids), "events": sorted(e for f in facts for e in f["event_ids"]), "split": "dev",
        "prompt": {"version": RUBRIC, "sha256": sha(prompt.encode()), "base_sha256": sha(base_prompt.encode())},
        "candidates": {"original": len(original), "expanded": len(final), "k_per_pool": K},
        "graph": {"related": {"sha256": rel_sha.hexdigest(), "criterion": "top_k:5", "embedding": "e5 (edge method e5_cosine_topk)"},
                  "depends_within": {"sha256": sha(dep_raw), "model": "deep10/Qwen3.8-Flash-Next", "partial": True,
                                     "pages_judged": len(judged_pages), "pages_total": 419},
                  "depends_cross": "not available"},
        "input_sha256": {p: file_sha(p) for p in (BASE + "facts.jsonl", BASE + "candidates.jsonl", "data/processed/k8s/units.jsonl",
                                                  OUT + "facts.jsonl", OUT + "candidates.jsonl", OUT + "protocol.md")},
    }
    with open(OUT + "manifest.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, indent=1)
    print(json.dumps(manifest["candidates"]), collections.Counter(s["pool"] for c in final for s in c["pool_sources"]))
    run_tool("chat_batches", ["export", "--phase", "pilot"])

def extend(a):
    """Amendment 1: add units that contain the old value literally but were in no pool. Earlier rows keep their place."""
    cand = rows(OUT + "candidates.jsonl")
    if any(s["pool"] == "P11_literal" for c in cand for s in c["pool_sources"]):
        sys.exit("already extended")
    facts, _ = dev_facts()
    have = {(c["fact_id"], c["unit_id"]) for c in cand}
    leaves = [u for u in rows("data/processed/k8s/units.jsonl") if u["unit_type"] in LEAF]
    texts = [norm(u["text"] + " " + (u.get("raw_text") or "")) for u in leaves]
    bm = build_pool.BM25([build_pool.toks(t) for t in texts])
    log = []
    for f in facts:
        fid, ov = f["fact_id"], norm(f["old_value"]).rstrip(".")
        hits = {i for i, t in enumerate(texts) if ov in t}
        missing = {i for i in hits if (fid, leaves[i]["unit_id"]) not in have}
        ranked = [i for _, i in bm.scores(build_pool.toks(f["statement"]), missing)][:K]
        random.Random(f"{SEED}-literal-{fid}").shuffle(ranked)
        n = sum(k[0] == fid for k in have)
        for o, i in enumerate(ranked, n + 1):
            u = leaves[i]
            cand.append({"fact_id": fid, "unit_id": u["unit_id"], "doc_id": u["doc_id"], "unit_type": u["unit_type"],
                         "content_hash": u["content_hash"], "in_old_gold": False, "contains_old_value": True,
                         "pool_sources": [{"pool": "P11_literal"}], "display_order": o, "pool_version": "ai-pilot-v1"})
        log.append({"fact_id": fid, "literal_units": len(hits), "already_pooled": len(hits) - len(missing),
                    "added": len(ranked), "left_out_over_budget": len(missing) - len(ranked)})
        print(log[-1])
    cand.sort(key=lambda c: (c["fact_id"], c["display_order"]))
    write(OUT + "candidates.jsonl", cand)
    write(OUT + "inputs/literal_coverage.jsonl", log)
    with open(OUT + "manifest.json", encoding="utf-8") as fh:
        m = json.load(fh)
    m["candidates"]["after_amendment_1"] = len(cand)
    for name in ("candidates.jsonl", "protocol.md"):
        with open(OUT + name, "rb") as fh:
            m["input_sha256"][OUT + name + " (amendment 1)"] = sha(fh.read())
    with open(OUT + "manifest.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(m, fh, indent=1)
    run_tool("chat_batches", ["export", "--phase", "pilot"])

def run_tool(name, args):
    build_pool.ROOT = OUT  # before the tool is imported: every tool copies ROOT from build_pool
    ann = importlib.import_module("llm_annotate")
    ann.PROMPT_VERSION, ann.MAX_UNIT, ann.MAX_CTX = RUBRIC, 10**6, 600
    mod = importlib.import_module(name)
    if name == "chat_batches":
        mod.MAX_UNIT, mod.MAX_CTX = 10**6, 600
    sys.argv = [name, *args]
    mod.main()

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--graph-repo", required=True)
    sub.add_parser("extend")
    t = sub.add_parser("tool")
    t.add_argument("name", choices=["chat_batches", "llm_annotate", "build_annotation_tool", "build_gold", "compare_llm"])
    t.add_argument("args", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    if a.cmd == "tool":
        run_tool(a.name, a.args)
    else:
        {"prepare": prepare, "extend": extend}[a.cmd](a)
