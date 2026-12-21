"""Agreement and adjudicated gold for the RQ1 second-tier gold set.

Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/tools/build_gold.py [--judgments DIR] [--adjudication FILE]

Inputs
  annotation/judgments/*.jsonl   exported by the annotation tool (one file per annotator and phase)
  annotation/adjudication.jsonl  optional: {"fact_id", "unit_id", "label", "tier", "dependency_kind", "note"}
Outputs (in rq1_second_tier/)
  agreement.json                 kappa, PSA, Krippendorff's alpha, with bootstrap CIs over facts
  disagreements.jsonl            pairs the adjudicator must decide (label or tier differ, or judged by one person)
  gold.jsonl                     one line per event of every fact that has judgments
Agreement is computed on answers before adjudication. cannot_judge is left out of agreement.
"""
import argparse, collections, glob, json, os, random, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import ROOT  # noqa: E402

ORD = {"not_affected": 0, "should_review": 1, "must_update": 2}
B = 1000
SEED = 20261221

def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return None if pe == 1 else (po - pe) / (1 - pe)

def psa(pairs):
    a = sum(1 for x, y in pairs if x and y)
    bc = sum(1 for x, y in pairs if x != y)
    return None if 2 * a + bc == 0 else 2 * a / (2 * a + bc)

def alpha_ordinal(pairs, k=3):
    """Krippendorff's alpha, ordinal metric, two coders, no missing values."""
    if not pairs:
        return None
    o = collections.Counter()
    for a, b in pairs:
        o[(a, b)] += 1
        o[(b, a)] += 1
    nc = collections.Counter()
    for (a, _), v in o.items():
        nc[a] += v
    n = sum(nc.values())
    def d(c, kk):
        lo, hi = min(c, kk), max(c, kk)
        s = sum(nc[g] for g in range(lo, hi + 1)) - (nc[lo] + nc[hi]) / 2
        return s * s
    do = sum(v * d(a, b) for (a, b), v in o.items())
    de = sum(nc[a] * nc[b] * d(a, b) for a in range(k) for b in range(k))
    if de == 0:
        return None
    return 1 - (n - 1) * do / de

def ci(fn, by_fact):
    facts = list(by_fact)
    point = fn([p for f in facts for p in by_fact[f]])
    rng = random.Random(SEED)
    vals = []
    for _ in range(B):
        s = [p for f in (rng.choice(facts) for _ in facts) for p in by_fact[f]]
        v = fn(s)
        if v is not None:
            vals.append(v)
    vals.sort()
    if point is None or not vals:
        return {"value": point, "ci95": None}
    return {"value": round(point, 3), "ci95": [round(vals[int(.025 * len(vals))], 3), round(vals[int(.975 * len(vals)) - 1], 3)]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--judgments", default=ROOT + "annotation/judgments")
    ap.add_argument("--adjudication", default=ROOT + "annotation/adjudication.jsonl")
    ap.add_argument("--out", default=ROOT)
    a = ap.parse_args()
    J = collections.defaultdict(dict)  # (fact, unit) -> annotator -> judgment
    for p in sorted(glob.glob(os.path.join(a.judgments, "*.jsonl"))):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                j = json.loads(l)
                J[(j["fact_id"], j["unit_id"])][j["annotator_id"]] = j
    annotators = sorted({x for v in J.values() for x in v})
    if len(annotators) != 2:
        print("warning: expected 2 annotators, found", annotators)
    adj = {}
    if os.path.exists(a.adjudication):
        for l in open(a.adjudication, encoding="utf-8"):
            if l.strip():
                x = json.loads(l)
                adj[(x["fact_id"], x["unit_id"])] = x
    # agreement
    bin_, t2, ordl = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
    final, dis = {}, []
    for key, by in J.items():
        f = key[0]
        js = [by[x] for x in annotators if x in by]
        if len(js) == 2 and all(j["label"] != "cannot_judge" for j in js):
            x, y = js
            bin_[f].append((x["label"] == "must_update", y["label"] == "must_update"))
            t2[f].append((x["tier"] == "T2", y["tier"] == "T2"))
            ordl[f].append((ORD[x["label"]], ORD[y["label"]]))
        agreed = len(js) == 2 and js[0]["label"] == js[1]["label"] != "cannot_judge" and js[0]["tier"] == js[1]["tier"]
        if key in adj:
            final[key] = {"label": adj[key]["label"], "tier": adj[key].get("tier"), "source": "adjudicated"}
        elif agreed:
            final[key] = {"label": js[0]["label"], "tier": js[0]["tier"], "source": "agreed"}
        else:
            reason = "single" if len(js) == 1 else "cannot_judge" if any(j["label"] == "cannot_judge" for j in js) else \
                     "tier" if js[0]["label"] == js[1]["label"] else "label"
            dis.append({"fact_id": key[0], "unit_id": key[1], "reason": reason,
                        "answers": {j["annotator_id"]: {k: j[k] for k in ("label", "tier", "dependency_kind", "evidence_span", "rationale")} for j in js}})
    rep = {"annotators": annotators, "n_pairs": sum(len(v) for v in bin_.values()), "n_facts": len(bin_),
           "binary_must_update": {"kappa": ci(lambda p: kappa(p), bin_), "psa": ci(psa, bin_)},
           "T2": {"psa": ci(psa, t2), "kappa": ci(lambda p: kappa(p), t2)},
           "ordinal_3_level": {"krippendorff_alpha": ci(alpha_ordinal, ordl)},
           "pilot_threshold": {"binary_kappa_min": 0.6, "T2_psa_min": 0.5},
           "n_disagreements": len(dis), "by_reason": dict(collections.Counter(d["reason"] for d in dis))}
    json.dump(rep, open(a.out + "agreement.json", "w", encoding="utf-8", newline="\n"), indent=1)
    with open(a.out + "disagreements.jsonl", "w", encoding="utf-8", newline="\n") as fh:
        for d in sorted(dis, key=lambda d: (d["fact_id"], d["unit_id"])):
            fh.write(json.dumps(d, ensure_ascii=False) + "\n")
    # gold per event
    units = {u["unit_id"]: u for u in map(json.loads, open("data/processed/k8s/units.jsonl", encoding="utf-8"))}
    def ancestors(uid):
        out, u = [], units[uid].get("parent_id")
        while u:
            if units[u]["unit_type"] == "section":
                out.append(u)
            u = units[u].get("parent_id")
        return out
    index = {e["event_id"]: e for e in map(json.loads, open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8"))}
    facts = [json.loads(l) for l in open(ROOT + "facts.jsonl", encoding="utf-8")]
    by_fact = collections.defaultdict(dict)
    for (f, u), v in final.items():
        by_fact[f][u] = v
    unresolved = collections.Counter(d["fact_id"] for d in dis if (d["fact_id"], d["unit_id"]) not in final)
    n_ev = 0
    with open(a.out + "gold.jsonl", "w", encoding="utf-8", newline="\n") as fh:
        for f in facts:
            if f["fact_id"] not in by_fact and not unresolved[f["fact_id"]]:
                continue
            for eid in f["event_ids"]:
                ev = index[eid]
                x = json.load(open("kubernetes/eval/" + ev["folder"] + "/expected.json", encoding="utf-8"))
                path = x["document_path_in_kb"]
                excluded = path if os.path.exists(path) else None
                exdoc = excluded.replace("kubernetes/docs/", "content/en/docs/") if excluded else None
                rows = {u: v for u, v in by_fact[f["fact_id"]].items() if units[u]["doc_id"] != exdoc}
                additive = ev["expected_classification"] == "additive"
                mu = {"T1": sorted(u for u, v in rows.items() if v["label"] == "must_update" and v["tier"] == "T1"),
                      "T2": sorted(u for u, v in rows.items() if v["label"] == "must_update" and v["tier"] == "T2")}
                if additive:
                    mu = {"T1": [], "T2": []}
                flagged = mu["T1"] + mu["T2"]
                fh.write(json.dumps({
                    "event_id": eid, "fact_id": f["fact_id"], "upload_as": ev["upload_as"],
                    "expected_classification": ev["expected_classification"], "excluded_doc": excluded,
                    "must_update": mu,
                    "should_review": [] if additive else sorted(u for u, v in rows.items() if v["label"] == "should_review"),
                    "judged_not_affected": sorted(u for u, v in rows.items() if v["label"] == "not_affected"),
                    "must_update_sections": sorted({s for u in flagged for s in ancestors(u)}),
                    "must_update_documents": sorted({units[u]["doc_id"].replace("content/en/docs/", "kubernetes/docs/") for u in flagged}),
                    "n_judged": len(rows), "n_unresolved": unresolved[f["fact_id"]],
                    "unjudged_policy": "not_affected; report condensed metrics too",
                    "additive_note": "additive: nothing must change; any flag counts as a false alarm" if additive else None,
                    "label_quality": "human, 2 annotators + adjudication",
                    "guideline_version": f["guideline_version"],
                }, ensure_ascii=False) + "\n")
                n_ev += 1
    print(json.dumps(rep, indent=1))
    print("gold events", n_ev, "-> gold.jsonl;", len(dis), "disagreements")

if __name__ == "__main__":
    main()
