"""Validate judgments, reconcile judges, compare with the existing DEV labels, compute the supported metrics.
Run from the kms-dataset root, again after each new judge or human file:
    python .../ai_pilot_v1/tools/analyze.py --judge-a <file> [--judge-b <file>]     (files in annotation/llm_judgments/)
Human files: put exports in annotation/judgments/. Nothing outside ai_pilot_v1/ is written.
"""
import argparse, collections, glob, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pilot import BASE, OUT, dev_facts, rows, write  # noqa: E402
from build_gold import ci, kappa, psa  # noqa: E402
from llm_annotate import KINDS, LABELS  # noqa: E402

TEXT = {"P1_bm25", "P2_dense", "P3_entity"}
flat = lambda s: " ".join(s.split())
cls = lambda j: j["tier"] or j["label"]  # T1, T2, should_review, not_affected, cannot_judge

def load_judge(path, cand, units, name):
    out, bad = {}, []
    for j in rows(path):
        k = (j["fact_id"], j["unit_id"])
        assert k in cand, f"unexpected record {k}"
        assert k not in out, f"duplicate judgment {k}"
        assert j["label"] in LABELS and (j["tier"] in ("T1", "T2")) == (j["label"] == "must_update"), k
        assert (j["dependency_kind"] in KINDS) == (j["tier"] == "T2"), k
        assert units[k[1]]["content_hash"] == cand[k]["content_hash"], f"content changed {k}"
        found = bool(j["evidence_span"]) and flat(j["evidence_span"]) in flat(units[k[1]]["text"])
        if j["label"] in ("must_update", "should_review") and not found:
            bad.append(k)
        out[k] = {"fact_id": k[0], "unit_id": k[1], "label": j["label"], "tier": j["tier"], "dependency_kind": j["dependency_kind"],
                  "evidence_span": j["evidence_span"], "evidence_found": found, "justification": j["rationale"],
                  "confidence": j["confidence"], "judge_model": j["annotator_id"].removeprefix("LLM:"),
                  "prompt_version": j["prompt_version"], "content_hash": cand[k]["content_hash"], "status": "llm_single"}
    write(OUT + f"judgments/{name}/judgments.jsonl", out.values())
    return out, {"judged": len(out), "missing": len(set(cand) - set(out)), "evidence_not_found": [list(k) for k in bad],
                 "labels": dict(collections.Counter(map(cls, out.values())))}

def pairs(A, B, fn):
    by = collections.defaultdict(list)
    for k in A.keys() & B.keys():
        if "cannot_judge" not in (A[k]["label"], B[k]["label"]):
            by[k[0]].append((fn(A[k]), fn(B[k])))
    return by

def agreement(A, B):
    if not A.keys() & B.keys():
        return None
    allp = [(cls(A[k]), cls(B[k])) for k in A.keys() & B.keys()]
    return {"n": len(allp), "raw": round(sum(a == b for a, b in allp) / len(allp), 3),
            "confusion": {f"{a}|{b}": n for (a, b), n in sorted(collections.Counter(allp).items())},
            "kappa_must_update": ci(kappa, pairs(A, B, lambda j: j["label"] == "must_update")),
            "psa_must_update": ci(psa, pairs(A, B, lambda j: j["label"] == "must_update")),
            "psa_T2": ci(psa, pairs(A, B, lambda j: j["tier"] == "T2"))}

def prf(pred, ref, is_pos):
    ks = [k for k in pred.keys() & ref.keys() if "cannot_judge" not in (pred[k]["label"], ref[k]["label"])]
    n = collections.Counter((is_pos(pred[k]), is_pos(ref[k])) for k in ks)
    tp, fp, fn, tn = n[True, True], n[True, False], n[False, True], n[False, False]
    r = lambda a, b: round(a / b, 3) if b else None
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "precision": r(tp, tp + fp), "recall": r(tp, tp + fn),
            "f1": r(2 * tp, 2 * tp + fp + fn), "false_negative_rate": r(fn, tp + fn), "false_positive_rate": r(fp, fp + tn)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge-a", required=True)
    ap.add_argument("--judge-b")
    a = ap.parse_args()
    facts, _ = dev_facts()
    ids = {f["fact_id"] for f in facts}
    cand = {(c["fact_id"], c["unit_id"]): c for c in rows(OUT + "candidates.jsonl")}
    assert {k[0] for k in cand} == ids
    original = {(c["fact_id"], c["unit_id"]) for c in rows(OUT + "inputs/original_candidates.jsonl")}
    units = {u["unit_id"]: u for u in rows("data/processed/k8s/units.jsonl")}
    seed_pages = {r["fact_id"]: set(r["seed_pages"]) for r in rows(OUT + "inputs/depends_coverage.jsonl")}
    ftype = {f["fact_id"]: f["fact_type"] for f in facts}
    d = OUT + "annotation/llm_judgments/"
    A, repA = load_judge(d + a.judge_a, cand, units, "judge_a")
    B, repB = load_judge(d + a.judge_b, cand, units, "judge_b") if a.judge_b else ({}, None)
    if B:
        assert next(iter(A.values()))["judge_model"] != next(iter(B.values()))["judge_model"], "two judges need two models"
    H = collections.defaultdict(dict)
    for p in glob.glob(OUT + "annotation/judgments/*.jsonl"):
        for j in rows(p):
            k = (j["fact_id"], j["unit_id"])
            assert k[0] in ids and (k in cand or j["added_by_search"]), f"{p}: unknown record {k}"
            H[j["annotator_id"]][k] = j

    # consensus: only two judges can agree; with one judge the agreed_* files stay empty
    files = {n: [] for n in ("agreed_t1", "agreed_t2", "agreed_should_review", "agreed_not_affected", "cannot_judge", "disagreements")}
    name = {"T1": "agreed_t1", "T2": "agreed_t2", "should_review": "agreed_should_review", "not_affected": "agreed_not_affected"}
    for k in sorted(cand):
        js = [J[k] for J in (A, B) if k in J]
        if any(j["label"] == "cannot_judge" for j in js):
            files["cannot_judge"].append({"fact_id": k[0], "unit_id": k[1], "judgments": js})
        elif len(js) == 2 and cls(js[0]) == cls(js[1]):
            files[name[cls(js[0])]].append({**js[0], "status": "llm_consensus", "judge_model": [j["judge_model"] for j in js]})
        elif len(js) == 2:
            files["disagreements"].append({"fact_id": k[0], "unit_id": k[1], "status": "llm_disagreement", "judgments": js})
    status = "llm_consensus" if B else "llm_single"
    both = lambda k, c: k in A and cls(A[k]) == c and (not B or k in B and cls(B[k]) == c)
    for n, sel in (("potential_first_tier_gaps", [k for k in cand if both(k, "T1") and not cand[k]["in_old_gold"]]),
                   ("potential_existing_label_errors", [k for k in cand if cand[k]["in_old_gold"] and k in A and not both(k, "T1")])):
        files[n] = [{**A[k], "status": status, "in_original_pool": k in original, "contains_old_value": cand[k]["contains_old_value"]}
                    for k in sorted(sel)]
    for n, r in files.items():
        write(OUT + f"consensus/{n}.jsonl", r)

    def describe(ks):
        src = {k: {s["pool"] for s in cand[k]["pool_sources"]} for k in ks}
        return {"n": len(ks), "facts": len({k[0] for k in ks}), "by_fact_type": dict(collections.Counter(ftype[k[0]] for k in ks)),
                "same_page_as_a_stating_unit": sum(cand[k]["doc_id"] in seed_pages[k[0]] for k in ks),
                "not_in_original_pool": sum(k not in original for k in ks), "from_amendment_1": sum("P11_literal" in src[k] for k in ks),
                "contains_old_value_literally": sum(cand[k]["contains_old_value"] for k in ks), "in_existing_labels": sum(cand[k]["in_old_gold"] for k in ks),
                "kinds": dict(collections.Counter(A[k]["dependency_kind"] for k in ks if A[k]["dependency_kind"])),
                "found_by_text_retrieval": sum(bool(src[k] & TEXT) for k in ks),
                "by_pool": dict(collections.Counter(p for k in ks for p in src[k])),
                "only_in_pool": dict(collections.Counter(next(iter(src[k])) for k in ks if len(src[k]) == 1))}
    pools = collections.Counter(p for c in cand.values() for p in {s["pool"] for s in c["pool_sources"]})
    only = collections.Counter(c["pool_sources"][0]["pool"] for c in cand.values() if len({s["pool"] for s in c["pool_sources"]}) == 1)
    human = {}
    for h, J in H.items():
        for jn, X in (("judge_a", A), ("judge_b", B)):
            if X:
                human[f"{jn}_vs_{h}"] = {"agreement": agreement(X, J), "must_update": prf(X, J, lambda j: j["label"] == "must_update"),
                                         "T1": prf(X, J, lambda j: j["tier"] == "T1"), "T2": prf(X, J, lambda j: j["tier"] == "T2")}
    rep = {"judge_a": repA, "judge_b": repB, "status_of_findings": status,
           "candidates": {"original": len(original), "expanded": len(cand), "overlap": len(original & set(cand)), "by_pool": dict(pools), "only_in_pool": dict(only)},
           "findings": {c: describe([k for k in cand if both(k, c)]) for c in ("T1", "T2", "should_review")},
           "existing_labels": {"n": sum(c["in_old_gold"] for c in cand.values()),
                               "confirmed_T1": sum(cand[k]["in_old_gold"] and both(k, "T1") for k in cand),
                               "potential_gaps": len(files["potential_first_tier_gaps"]), "potential_errors": len(files["potential_existing_label_errors"])},
           "per_fact": {f: {"type": ftype[f], **{c: sum(1 for k in cand if k[0] == f and both(k, c)) for c in ("T1", "T2", "should_review")}} for f in sorted(ids)},
           "ai_ai_agreement": agreement(A, B) if B else "unavailable: one judge",
           "human_human_agreement": agreement(*H.values()) if len(H) == 2 else "unavailable: no two independent human files",
           "ai_human": human or "unavailable: no human judgments"}
    os.makedirs(OUT + "analysis", exist_ok=True)
    with open(OUT + "analysis/metrics.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(rep, fh, indent=1)
    print(json.dumps(rep, indent=1))

if __name__ == "__main__":
    # self-check of the metric code on a known table
    y, n = {"label": "must_update", "tier": "T1"}, {"label": "not_affected", "tier": None}
    t = prf({1: y, 2: y, 3: n, 4: n}, {1: y, 2: n, 3: y, 4: n}, lambda j: j["tier"] == "T1")
    assert (t["precision"], t["recall"], t["f1"], t["false_positive_rate"]) == (0.5, 0.5, 0.5, 0.5)
    main()
