"""Compare LLM pre-annotation with the human annotators (pilot), to decide whether the LLM
may pre-annotate the main set.

Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/tools/compare_llm.py annotation/llm_judgments/pilot_<model>.jsonl
(paths are relative to rq1_second_tier/). Reads annotation/judgments/*.jsonl and, if present,
annotation/adjudication.jsonl. Writes llm_vs_human_<file name>.json.

Decision rule agreed in the design: the LLM may pre-annotate the main set if its kappa with each
human is within 0.1 of the human-human kappa, and it misses at most 10% of the units the humans
labelled must_update (its recall on human must_update >= 0.9).
"""
import collections, glob, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import ROOT  # noqa: E402
from build_gold import kappa, psa, ci  # noqa: E402

def load(path):
    out = {}
    for l in open(path, encoding="utf-8"):
        if l.strip():
            j = json.loads(l)
            out[(j["fact_id"], j["unit_id"])] = j
    return out

def main():
    llm_path = os.path.join(ROOT, sys.argv[1])
    L = load(llm_path)
    H = collections.defaultdict(dict)
    for p in sorted(glob.glob(ROOT + "annotation/judgments/*.jsonl")):
        for k, j in load(p).items():
            H[j["annotator_id"]][k] = j
    humans = sorted(H)
    adj = load(ROOT + "annotation/adjudication.jsonl") if os.path.exists(ROOT + "annotation/adjudication.jsonl") else {}
    # human final: agreed or adjudicated
    final = {}
    for k in set().union(*[set(H[h]) for h in humans]) if humans else set():
        js = [H[h][k] for h in humans if k in H[h]]
        if k in adj:
            final[k] = adj[k]
        elif len(js) == len(humans) == 2 and js[0]["label"] == js[1]["label"] != "cannot_judge" and js[0]["tier"] == js[1]["tier"]:
            final[k] = js[0]
    def pairs(A, B, fn):
        by = collections.defaultdict(list)
        for k in set(A) & set(B):
            if A[k]["label"] != "cannot_judge" and B[k]["label"] != "cannot_judge":
                by[k[0]].append(fn(A[k], B[k]))
        return by
    mu = lambda a, b: (a["label"] == "must_update", b["label"] == "must_update")
    t2 = lambda a, b: (a.get("tier") == "T2", b.get("tier") == "T2")
    rep = {"llm_file": sys.argv[1], "humans": humans, "n_llm": len(L), "n_human_final": len(final)}
    who = {h: H[h] for h in humans}
    who["LLM"] = L
    names = humans + ["LLM"]
    for i, x in enumerate(names):
        for y in names[i + 1:]:
            rep[f"{x}_vs_{y}"] = {"binary_kappa": ci(kappa, pairs(who[x], who[y], mu)),
                                  "T2_psa": ci(psa, pairs(who[x], who[y], t2))}
    hm = {k for k, v in final.items() if v["label"] == "must_update"}
    ht2 = {k for k, v in final.items() if v.get("tier") == "T2"}
    lm = {k for k, v in L.items() if v["label"] == "must_update"}
    lm_any = {k for k, v in L.items() if v["label"] in ("must_update", "should_review")}
    both = set(final) & set(L)
    def ratio(a, b):
        return None if not b else round(len(a & b) / len(b), 3)
    rep["vs_human_final"] = {
        "llm_recall_must_update": ratio(lm & both, hm & both),
        "llm_recall_T2": ratio(lm & both, ht2 & both),
        "llm_precision_must_update": ratio(hm & both, lm & both),
        "llm_flag_any_recall_must_update": ratio(lm_any & both, hm & both),
        "share_flagged_by_llm": None if not both else round(len(lm_any & both) / len(both), 3),
    }
    hh = rep.get(f"{humans[0]}_vs_{humans[1]}", {}).get("binary_kappa", {}).get("value") if len(humans) == 2 else None
    lk = [rep[f"{h}_vs_LLM"]["binary_kappa"]["value"] for h in humans]
    rec = rep["vs_human_final"]["llm_flag_any_recall_must_update"]
    rep["decision"] = {"human_human_kappa": hh, "llm_human_kappa": lk, "llm_flag_recall": rec,
                       "llm_may_pre_annotate": bool(hh is not None and all(v is not None and v >= hh - 0.1 for v in lk)
                                                    and rec is not None and rec >= 0.9)}
    out = ROOT + "llm_vs_human_" + os.path.basename(llm_path).replace(".jsonl", ".json")
    json.dump(rep, open(out, "w", encoding="utf-8", newline="\n"), indent=1)
    print(json.dumps(rep["decision"], indent=1), "\n->", out)

if __name__ == "__main__":
    main()
