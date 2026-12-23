"""PRIVATE agreement analysis of the V2 judges. Prints no result. Run from the kms-dataset root (needs numpy):
    freeze    hash protocol, script and inputs, before the labels are compared
    run       Judge A against Judge B -> internal/private_agreement/
    human     judges against people; refuses until A1 and A2 have judged all primary units"""
import collections, contextlib, csv, hashlib, io, json, math, os, sys, time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import v2  # noqa: E402

CATS = ["must_update_T1", "must_update_T2", "should_review", "not_affected", "cannot_judge"]
T1, T2, SR, NA, CJ = range(5)
B, SEED, NEG = 10000, 20261221, 150
POPS = {"primary": ("primary",), "secondary": ("secondary",), "combined": ("primary", "secondary")}
OUT = v2.INT + "private_agreement/"
UNDEF = "undefined"

def cat(j):
    return CATS.index({"T1": "must_update_T1", "T2": "must_update_T2"}.get(j["tier"], j["label"]))

def sha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

def inputs():
    names = [v2.INT + x for x in ("judgments/judge_a.jsonl", "judgments/judge_b.jsonl", "candidates.jsonl", "facts.jsonl", "lexicon.json", "manifest.json", "batches_r1.json")]
    return {p: sha(p) for p in [OUT + "ANALYSIS_PROTOCOL.md", os.path.relpath(__file__).replace("\\", "/")] + names}

def load():
    scen = {s["fact_id"]: s for s in v2.rows(v2.INT + "facts.jsonl")}
    cand = {(c["fact_id"], c["unit_id"]): c for c in v2.rows(v2.INT + "candidates.jsonl")}
    out = []
    for n in ("judge_a", "judge_b"):
        rs = v2.rows(v2.INT + f"judgments/{n}.jsonl")
        J = {(j["fact_id"], j["unit_id"]): j for j in rs}
        assert len(rs) == len(J) == 1479 and J.keys() == cand.keys(), f"{n}: missing, duplicate or unknown judgment"
        assert {j["prompt_version"] for j in rs} == {v2.VERSION} and len({j["judge_model"] for j in rs}) == 1
        assert all(j["content_hash"] == cand[k]["content_hash"] for k, j in J.items())
        assert all((j["label"] == "must_update") == (j["tier"] in ("T1", "T2")) and (j["tier"] == "T2") == bool(j["dependency_kind"]) and not (j["mixed_roles"] and j["tier"] != "T1") for j in rs)
        out.append(J)
    assert {s["split"] for s in scen.values()} == {"dev"} and len({s["base_fact_id"] for s in scen.values()}) == 10
    return scen, cand, *out

# ---- metrics on stacks of matrices (draw, text class, A, B); nan = undefined
def div(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return np.divide(a, b, out=np.full(np.broadcast(a, b).shape, np.nan), where=b != 0)

def core(C):
    n, ra, rb = C.sum((-1, -2)), C.sum(-1), C.sum(-2)
    po, pe = div(np.trace(C, axis1=-2, axis2=-1), n), div((ra * rb).sum(-1), n * n)
    nc, m = ra + rb, 2 * n
    de = 1 - div((nc * (nc - 1)).sum(-1), m * (m - 1))
    clean = lambda x: np.where(np.abs(x) < 1e-12, 0, x)
    return {"raw_agreement": po, "cohen_kappa": div(po - pe, clean(1 - pe)), "krippendorff_alpha": 1 - div(1 - po, clean(de))}

def specific(a, b, c, d):
    return {"psa": div(2 * a, 2 * a + b + c), "nsa": div(2 * d, 2 * d + b + c)}

def one_vs_rest(C, i):
    a = C[..., i, i]
    b, c = C[..., i, :].sum(-1) - a, C[..., :, i].sum(-1) - a
    return a, b, c, C.sum((-1, -2)) - a - b - c

def binary(C, cj=None):
    pos, neg = [T1, T2] + [CJ] * (cj == "impact"), [SR, NA] + [CJ] * (cj == "no_impact")
    f = lambda r, c: C[..., r, :][..., c].sum((-1, -2))
    M = np.stack([np.stack([f(pos, pos), f(pos, neg)], -1), np.stack([f(neg, pos), f(neg, neg)], -1)], -2)
    return {**core(M), **specific(M[..., 0, 0], M[..., 0, 1], M[..., 1, 0], M[..., 1, 1])}

def stats(T):
    C, r = T.sum(1), {}
    def put(name, d):
        r.update({f"{name}.{k}": v for k, v in d.items()})
    put("five_category", core(C))
    put("without_cannot_judge", core(C[..., :4, :4]))
    put("impact", binary(C))
    put("impact_cannot_judge_as_impact", binary(C, "impact"))
    put("impact_cannot_judge_as_no_impact", binary(C, "no_impact"))
    tier = core(C[..., :2, :2])
    put("tier_given_both_must_update", {k: tier[k] for k in ("raw_agreement", "cohen_kappa")})
    for i, c in enumerate(CATS):
        put(c, specific(*one_vs_rest(C, i)))
    for x, n in ((0, "T2_explicit"), (1, "T2_implicit")):
        put(n, specific(*one_vs_rest(T[:, x], T2)))
    return r

def num(x):
    return UNDEF if x is None or not math.isfinite(x) else round(float(x), 4)

def estimate(T):
    """T: (fact, text class, A, B). Point value, fact bootstrap, values per fact and leave-one-out range."""
    k = len(T)
    W = np.random.default_rng(SEED).multinomial(k, [1 / k] * k, size=B)
    point, boot = stats(T.sum(0)[None]), stats(np.tensordot(W, T, 1))
    fact, loo = stats(T), stats(T.sum(0)[None] - T)
    out = {}
    for m, v in point.items():
        b, f, l = (x[m][np.isfinite(x[m])] for x in (boot, fact, loo))
        ok = len(b) >= 0.95 * B and math.isfinite(v[0])
        out[m] = {"value": num(v[0]), "ci95": [num(x) for x in np.percentile(b, [2.5, 97.5])] if ok else UNDEF, "defined_draws": len(b),
                  "per_fact": {"defined_facts": len(f), **({"median": num(np.median(f)), "min": num(f.min()), "max": num(f.max())} if len(f) else {})},
                  "leave_one_fact_out": [num(l.min()), num(l.max())] if len(l) else UNDEF}
    return out

def write_csv(name, rs):
    with open(OUT + name, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, list(rs[0]))
        w.writeheader()
        w.writerows(rs)

def table(head, rs):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(x) for x in r) + " |" for r in rs])

def show(e):
    v, c = e["value"], e["ci95"]
    f = lambda x: x if isinstance(x, str) else f"{x:.3f}"
    return f(v) + ("" if v == UNDEF else f" ({f(c[0])} to {f(c[1])})" if c != UNDEF else " (no interval)")

def run():
    with open(OUT + "frozen.json", encoding="utf-8") as fh:
        frozen = json.load(fh)
    assert inputs() == frozen["sha256"], "protocol, script or an input changed after the freeze"
    if os.path.exists(OUT + "agreement_metrics.json"):
        sys.exit("already analysed; results are not overwritten")
    scen, cand, A, Bj = load()
    with open(v2.INT + "lexicon.json", encoding="utf-8") as fh:
        lex = json.load(fh)
    rep = {"iterations": B, "seed": SEED, "judge_a_model": next(iter(A.values()))["judge_model"], "judge_b_model": next(iter(Bj.values()))["judge_model"], "populations": {}}
    conf, facts_csv, tiers, md = [], [], [], {}
    for pop, prios in POPS.items():
        keys = [k for k in cand if scen[k[0]]["priority"] in prios]
        base = sorted({scen[k[0]]["base_fact_id"] for k in keys})
        T = np.zeros((len(base), 2, 5, 5))
        for k in keys:
            T[base.index(scen[k[0]]["base_fact_id"]), 0 if cand[k]["lexical"] else 1, cat(A[k]), cat(Bj[k])] += 1
        C, est = T.sum((0, 1)), estimate(T)
        for i, c in enumerate(CATS):
            conf.append({"population": pop, "judge_a": c, **{"judge_b_" + d: int(C[i, j]) for j, d in enumerate(CATS)}, "judge_a_total": int(C[i].sum())})
        conf.append({"population": pop, "judge_a": "judge_b_total", **{"judge_b_" + d: int(C[:, j].sum()) for j, d in enumerate(CATS)}, "judge_a_total": int(C.sum())})
        trs = []
        def tier_row(name, M, i, metric, scope):
            a, b, c, d = (int(x) for x in one_vs_rest(M.sum(0), i))
            F = one_vs_rest(M, i)
            nf = int(((F[0] + F[1] + F[2]) > 0).sum())
            e = est[metric]
            ci = e["ci95"] if e["ci95"] != UNDEF else [UNDEF, UNDEF]
            trs.append({"population": pop, "category": name, "units_in_scope": scope, "judge_a": a + b, "judge_b": a + c, "both": a, "a_only": b, "b_only": c, "psa": e["value"],
                        "ci95_low": ci[0], "ci95_high": ci[1], "facts": nf, "sparse": nf < 5 or a + b + c < 10})
        for i, c in enumerate(CATS):
            tier_row(c, T.sum(1), i, f"{c}.psa", int(C.sum()))
        for x, n in ((0, "T2_explicit"), (1, "T2_implicit")):
            tier_row(n, T[:, x], T2, f"{n}.psa", int(T[:, x].sum()))
        mix = collections.Counter((A[k]["mixed_roles"], Bj[k]["mixed_roles"]) for k in keys)
        a, b, c = mix[True, True], mix[True, False], mix[False, True]
        nf = len({scen[k[0]]["base_fact_id"] for k in keys if A[k]["mixed_roles"] or Bj[k]["mixed_roles"]})
        trs.append({"population": pop, "category": "mixed_role", "units_in_scope": len(keys), "judge_a": a + b, "judge_b": a + c, "both": a, "a_only": b, "b_only": c,
                    "psa": num(2 * a / (2 * a + b + c)) if a + b + c else UNDEF, "ci95_low": UNDEF, "ci95_high": UNDEF, "facts": nf, "sparse": nf < 5 or a + b + c < 10})
        tiers += trs
        per = stats(T)
        for n, f in enumerate(base):
            M = T[n].sum(0)
            facts_csv.append({"population": pop, "fact_id": f, "units": int(M.sum()), "disagreements": int(M.sum() - np.trace(M)), "must_update_a": int(M[:2].sum()), "must_update_b": int(M[:, :2].sum()),
                              **{m: num(per[m][n]) for m in ("five_category.raw_agreement", "five_category.cohen_kappa", "five_category.krippendorff_alpha", "impact.raw_agreement", "impact.cohen_kappa",
                                                             "impact.psa", "impact.nsa", "tier_given_both_must_update.raw_agreement", "must_update_T1.psa", "must_update_T2.psa")}})
        both = C[:2, :2]
        dis = int(C.sum() - np.trace(C))
        rep["populations"][pop] = {
            "units": int(C.sum()), "scenarios": len({k[0] for k in keys}), "facts": len(base), "disagreements": dis, "disagreement_share": num(dis / C.sum()),
            "impact_units": int(C[:4, :4].sum()), "cannot_judge_either": int(C.sum() - C[:4, :4].sum()), "both_must_update": int(both.sum()),
            "impact_disagreements": int(C[:2, 2:4].sum() + C[2:4, :2].sum()), "tier_only_disagreements": int(both[0, 1] + both[1, 0]),
            "marginals": {"judge_a": dict(zip(CATS, C.sum(1).astype(int).tolist())), "judge_b": dict(zip(CATS, C.sum(0).astype(int).tolist()))}, "metrics": est}
        md[pop] = (C, est, trs)
    write_csv("confusion_matrix.csv", conf)
    write_csv("per_fact_agreement.csv", facts_csv)
    write_csv("tier_agreement.csv", tiers)

    names = {frozenset((T1, T2)): "T1_vs_T2", frozenset((T1, NA)): "must_update_vs_not_affected", frozenset((T2, NA)): "must_update_vs_not_affected", frozenset((T1, SR)): "must_update_vs_should_review",
             frozenset((T2, SR)): "must_update_vs_should_review", frozenset((SR, NA)): "should_review_vs_not_affected"}
    short = lambda j: {"category": CATS[cat(j)], "dependency_kind": j["dependency_kind"], "mixed_roles": j["mixed_roles"], "evidence_span": j["evidence_span"], "justification": j["justification"], "confidence": j["confidence"]}
    dis, cons, types, flows, ftypes = [], [], collections.Counter(), collections.defaultdict(list), collections.Counter()
    for k, c in cand.items():
        a, b, s = A[k], Bj[k], scen[k[0]]
        x, y, t = cat(a), cat(b), []
        if x != y:
            t.append(names.get(frozenset((x, y)), "cannot_judge_vs_other"))
            flows[s["priority"], x, y].append(k)
        if CJ in (x, y):
            t.append("insufficient_context")
        if a["mixed_roles"] != b["mixed_roles"]:
            t.append("mixed_role_differs")
        if x == y == T2 and bool(v2.lexical(s["base_fact_id"], {"text": a["evidence_span"]}, lex)) != bool(v2.lexical(s["base_fact_id"], {"text": b["evidence_span"]}, lex)):
            t.append("t2_evidence_differs")
        common = {"fact_id": k[0], "base_fact_id": s["base_fact_id"], "population": s["priority"], "unit_id": k[1], "content_hash": c["content_hash"]}
        if t:
            types.update((s["priority"], z) for z in t)
            ftypes[s["priority"], s["base_fact_id"]] += x != y
            dis.append({**common, "types": t, "text_has_identifier": bool(c["lexical"]), "generic_value": lex[s["base_fact_id"]]["generic"], "judge_a": short(a), "judge_b": short(b), "resolution": None})
        status = ("disagreement_requires_review" if x != y else "mixed_role_requires_adjudication" if a["mixed_roles"] or b["mixed_roles"] else
                  "agreed_cannot_judge_unresolved" if x == CJ else "agreed_" + CATS[x])
        cons.append({**common, "status": status, "judge_a": CATS[x], "judge_b": CATS[y], "mixed_role_any": a["mixed_roles"] or b["mixed_roles"],
                     "t2_text": ("T2_explicit" if c["lexical"] else "T2_implicit") if T2 in (x, y) else None, "provisional": True, "human_validated": False, "ground_truth": False})
    v2.write(OUT + "disagreements.jsonl", dis)
    v2.write(OUT + "provisional_consensus.jsonl", cons)
    fact_of = lambda ks: len({scen[k[0]]["base_fact_id"] for k in ks})
    systematic = [{"judge_a": CATS[x], "judge_b": CATS[y], "units": len(ks), "facts": fact_of(ks), "opposite": len(flows.get((p, y, x), []))}
                  for (p, x, y), ks in sorted(flows.items()) if p == "primary" and len(ks) >= 5 and fact_of(ks) >= 3 and 3 * len(flows.get((p, y, x), [])) <= len(ks)]
    by = {}
    for name, fn in (("unit_type", lambda k: cand[k]["unit_type"]), ("text_has_identifier", lambda k: bool(cand[k]["lexical"])), ("lowest_confidence", lambda k: min(A[k]["confidence"], Bj[k]["confidence"]))):
        g = collections.defaultdict(list)
        for k in cand:
            if scen[k[0]]["priority"] == "primary":
                g[fn(k)].append(cat(A[k]) != cat(Bj[k]))
        by[name] = {str(x): {"units": len(v), "disagreements": sum(v)} for x, v in sorted(g.items(), key=str)}
    status = {p: dict(collections.Counter(c["status"] for c in cons if c["population"] == p)) for p in ("primary", "secondary")}
    rep.update(disagreement_types={p: {t: n for (q, t), n in sorted(types.items()) if q == p} for p in ("primary", "secondary")}, possible_systematic_differences_primary=systematic,
               disagreements_by_primary=by, consensus_status=status)
    v2.dump(OUT + "agreement_metrics.json", rep)
    report(rep, md, ftypes)
    design(cons, scen)
    print("analysis complete; results are only in", OUT)

def report(rep, md, ftypes):
    L = ["# Agreement between Judge A and Judge B: PRIVATE", "", "**Not for A1, A2 or an adjudicator before their own labels are final. Never copy it into a package.**", "",
         f"Judge A: `{rep['judge_a_model']}`. Judge B: `{rep['judge_b_model']}`. Method: `ANALYSIS_PROTOCOL.md`, frozen before the comparison. Agreement between two AI models is not accuracy: both can be wrong "
         "in the same way. Values are pooled over units; brackets hold the 95% interval from resampling facts.", ""]
    for pop, (C, est, trs) in md.items():
        P = rep["populations"][pop]
        L += [f"## {pop.capitalize()}: {P['scenarios']} scenarios, {P['units']} units, {P['facts']} independent facts", ""]
        if pop == "combined":
            L += ["Descriptive only. The secondary scenarios repeat facts and units of the primary ones.", ""]
        L += [f"The judges differ on {P['disagreements']} of {P['units']} units ({100 * P['disagreement_share']:.1f}%): {P['impact_disagreements']} on whether there is an impact, {P['tier_only_disagreements']} only on the tier. "
              f"At least one judge answered cannot_judge on {P['cannot_judge_either']}.", "",
              table(["Analysis", "Raw", "Cohen's kappa", "Krippendorff's alpha", "PSA", "NSA"], [[t] + [show(est[f"{m}.{x}"]) if f"{m}.{x}" in est else "-" for x in ("raw_agreement", "cohen_kappa", "krippendorff_alpha", "psa", "nsa")] for t, m in (
                  ("Five categories", "five_category"), ("Without cannot_judge", "without_cannot_judge"), ("Impact, yes or no", "impact"), ("Impact, cannot_judge = impact", "impact_cannot_judge_as_impact"),
                  ("Impact, cannot_judge = no impact", "impact_cannot_judge_as_no_impact"), (f"T1 or T2, both must_update (n = {P['both_must_update']})", "tier_given_both_must_update"))]), "",
              "Confusion matrix (rows Judge A, columns Judge B):", "", table(["A \\ B"] + CATS + ["total"], [[c] + [int(x) for x in C[i]] + [int(C[i].sum())] for i, c in enumerate(CATS)] + [["total"] + [int(x) for x in C.sum(0)] + [int(C.sum())]]), "",
              table(["Category", "A", "B", "Both", "A only", "B only", "PSA", "Facts", "Sparse"], [[t["category"], t["judge_a"], t["judge_b"], t["both"], t["a_only"], t["b_only"], show(est[t["category"] + ".psa"]) if t["category"] + ".psa" in est else t["psa"], t["facts"], "yes" if t["sparse"] else "no"] for t in trs]), "",
              "Per fact (median, lowest, highest) and range when one fact is left out:", "",
              table(["Metric", "Median", "Lowest", "Highest", "Facts with a value", "Leave one out"], [[t, *(est[m]["per_fact"].get(x, UNDEF) for x in ("median", "min", "max")), est[m]["per_fact"]["defined_facts"], "undefined" if est[m]["leave_one_fact_out"] == UNDEF else " to ".join(map(str, est[m]["leave_one_fact_out"]))]
                                                                                     for t, m in (("Five-category kappa", "five_category.cohen_kappa"), ("Impact kappa", "impact.cohen_kappa"), ("Impact PSA", "impact.psa"), ("T2 PSA", "must_update_T2.psa"))]), ""]
    kinds = sorted({t for d in rep["disagreement_types"].values() for t in d})
    L += ["## Disagreements", "", "One unit can have several types. Full list: `disagreements.jsonl`. None is resolved.", "",
          table(["Type", "Primary", "Secondary"], [[t, rep["disagreement_types"]["primary"].get(t, 0), rep["disagreement_types"]["secondary"].get(t, 0)] for t in kinds]) if kinds else "None.", "",
          "Primary disagreements per fact: " + (", ".join(f"`{f[:8]}` {n}" for (p, f), n in ftypes.most_common() if p == "primary" and n) or "none") + ".", "", "**Possible systematic differences** (rule in the protocol; primary):", ""]
    S = rep["possible_systematic_differences_primary"]
    L += [table(["Judge A says", "Judge B says", "Units", "Facts", "Opposite direction"], [[s["judge_a"], s["judge_b"], s["units"], s["facts"], s["opposite"]] for s in S]) if S else "No direction meets the rule.", "", "Where primary disagreements occur:", "",
          table(["Group", "Value", "Units", "Disagreements"], [[g, x, v["units"], v["disagreements"]] for g, d in rep["disagreements_by_primary"].items() for x, v in d.items()]), "",
          "## Provisional consensus", "", table(["Status", "Primary", "Secondary"], [[s, *(rep["consensus_status"][p].get(s, 0) for p in ("primary", "secondary"))] for s in sorted({s for d in rep["consensus_status"].values() for s in d})]), "",
          "Nothing here is ground truth. An agreed cannot_judge stays unresolved.", "", "## How far this goes", "",
          "- There are only 10 independent facts, 6 of them in the secondary set. Intervals from so few facts are usually too narrow, and no significance is claimed.",
          "- Where one category dominates, raw agreement and NSA are high almost by default. Kappa and PSA say more then.",
          "- Rows marked sparse are too small to interpret.", "- The pool is enriched, so counts say nothing about how common T1 or T2 is in the whole corpus.",
          "- All scenarios but one show text written by a Claude model, the family of Judge A. One primary scenario shows text by an OpenAI model, the family of Judge B. The effect of the writer cannot be separated from that one fact.",
          "- This comparison cannot show whether DEPENDS helps: no candidate came from a DEPENDS edge."]
    with open(OUT + "AI_AI_AGREEMENT_REPORT.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L) + "\n")

def design(cons, scen):
    P = [c for c in cons if c["population"] == "primary"]
    neg = collections.Counter(c["base_fact_id"] for c in P if c["status"] == "agreed_not_affected")
    dis = sum(c["status"] == "disagreement_requires_review" for c in P)
    N = sum(neg.values())
    flagged = len(P) - N - dis
    n = {f: min(x, max(5, round(NEG * x / N))) for f, x in neg.items()}
    m = sum(n.values())
    total = flagged + dis + m
    h = lambda u: f"{u * 30 / 3600:.1f}-{u * 60 / 3600:.1f}"
    miss = 1 - 0.05 ** (1 / m)
    text = f"""# Human validation: two designs. PRIVATE

It holds counts from the AI judges, so A1, A2 and adjudicators must not see it. Neither design is changed or started here. **Design A stays in force.**

## Workload (each person, 30-60 seconds per unit)

| | Design A: all units | Design B: sample |
|---|---|---|
| Units | {len(P)} | {total} |
| Hours | {h(len(P))} | {h(total)} |
| Units judged by both | {2 * len(P)} judgments | {2 * total} judgments |

Adjudication comes on top in both designs.

## Design B in detail (proposal, no sample drawn)

| Stratum | Units | Taken | Inclusion probability | Weight |
|---|---|---|---|---|
| Judges agree on something other than not_affected, or mixed role | {flagged} | {flagged} | 1 | 1 |
| Judges disagree | {dis} | {dis} | 1 | 1 |
| Judges agree on not_affected | {N} | {m} | by fact, below | 1 / probability |

{table(["Fact", "Agreed not_affected", "Taken", "Probability", "Weight"], [[f"`{f[:8]}`", neg[f], n[f], f"{n[f] / neg[f]:.3f}", f"{neg[f] / n[f]:.2f}"] for f in sorted(neg)])}

- **Drawing:** a new fixed seed, without replacement inside each fact; list and hashes frozen before use.
- **Blinding:** same page and evidence; units shuffled inside each scenario; no word about strata, counts or sampling. The research team keeps the strata file. Each scenario shows fewer units than in
  Design A, and annotators may notice that more of them are affected, which can move their threshold.

## What Design B can and cannot show

- **Unweighted results are biased.** Affected units are over-represented. Precision, recall, kappa and prevalence must use the weights (Horvitz-Thompson), with facts resampled for the intervals.
- **Missed units are the weak spot.** Units both judges missed can only appear in the sampled stratum. Finding none among {m} still allows up to {100 * miss:.1f}% missed (95% bound, treating units as independent), about {miss * N:.0f}
  of {N} units. One missed unit found counts {min(neg[f] / n[f] for f in neg):.1f} to {max(neg[f] / n[f] for f in neg):.1f} times, so recall becomes unstable.
- **Units, not facts, are saved.** Both designs have 10 independent facts, and the clustering limits precision in both.
- **The strata come from the AI judges** that are being evaluated. Weights correct the estimate, not the small numbers.
- Weighted human-human kappa is possible but harder to explain than the plain one.

## Comparison

| | Design A | Design B |
|---|---|---|
| Labels independent of the AI judges | fully | labels yes, choice of units no |
| Recall of the AI judges | direct count | weighted estimate with wide interval |
| Finds what both judges missed | yes, in the pool | only by chance |
| Human-human kappa | plain | weighted |
| Reusable for other methods later | yes | limited: unsampled units have no human label |
| Time | higher | lower |

**Suggestion:** keep Design A for this pilot. It tests whether the AI judges can be trusted, and that depends on what both missed. Design B becomes useful for the larger main set, if Design A shows few joint misses. If time is short, a safer
saving is to let both people finish whole scenarios in a random order fixed in advance and report the finished ones only.
"""
    with open(OUT + "HUMAN_VALIDATION_DESIGN.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

def human():
    """Reference = units where both people agree and none marked mixed roles, plus adjudicated units (as in v2.py analyze)."""
    scen, cand, A, Bj = load()
    H, need = v2.humans(), {k for k in cand if scen[k[0]]["priority"] == "primary"}
    if set(H) != {"A1", "A2"} or any(need - x.keys() for x in H.values()):
        sys.exit("not run: needs the complete primary exports of A1 and A2 in internal/human/judgments/")
    with contextlib.redirect_stdout(io.StringIO()):
        v2.analyze(None)  # human-human and AI-human kappa, precision, recall, F1 per tier, acceptance criteria
    with open(v2.INT + "analysis/metrics.json", encoding="utf-8") as fh:
        m = json.load(fh)
    adj_file = v2.INT + "human/adjudication.jsonl"
    adj = {(j["fact_id"], j["unit_id"]): j for j in v2.rows(adj_file)} if os.path.exists(adj_file) else {}
    h1, h2 = H["A1"], H["A2"]
    ref = {**{k: h1[k] for k in h1.keys() & h2.keys() if v2.cls(h1[k]) == v2.cls(h2[k]) != "cannot_judge" and not (h1[k].get("mixed_roles") or h2[k].get("mixed_roles"))}, **adj}
    fam = {}
    for e in v2.rows("kubernetes/eval/incoming_documents/index.jsonl"):
        if e["split"] == "dev":
            fam[e["event_id"]] = e["generator_family"]
    errors, family = [], {}
    pos = lambda j: j["label"] == "must_update"
    for name, J in (("judge_a", A), ("judge_b", Bj)):
        for k in sorted(ref.keys() & J.keys()):
            if pos(ref[k]) and not pos(J[k]):
                errors.append({"judge": name, "fact_id": k[0], "unit_id": k[1], "human": v2.cls(ref[k]), "ai": v2.cls(J[k]), "severity": {"should_review": "flagged_for_review", "cannot_judge": "undecided"}.get(J[k]["label"], "missed"),  # undecided: not in precision or recall
                               "t2_text": ("explicit" if cand[k]["lexical"] else "implicit") if ref[k]["tier"] == "T2" else None, "ai_justification": J[k]["justification"]})
        for f in sorted({fam[s["evidence_from"]] for s in scen.values()}):
            ids = {i for i, s in scen.items() if s["priority"] == "primary" and fam[s["evidence_from"]] == f}
            family.setdefault(f, {"facts": len(ids)})[name] = v2.prf({k: j for k, j in J.items() if k[0] in ids}, {k: j for k, j in ref.items() if k[0] in ids}, pos)
    v2.dump(OUT + "ai_human_metrics.json", {"primary": m["primary"], "acceptance": m.get("acceptance_primary"), "reference_units": len(ref), "units_without_reference": len(need - ref.keys()),
                                            "by_writer_of_the_evidence": family, "writer_comparison_usable": all(v["facts"] >= 3 for v in family.values())})
    v2.write(OUT + "ai_human_false_negatives.jsonl", errors)
    print("AI-human analysis complete; results are only in", OUT)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) == 2 else ""
    if cmd == "freeze":
        if os.path.exists(OUT + "frozen.json"):
            sys.exit("already frozen")
        load()
        v2.dump(OUT + "frozen.json", {"frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "sha256": inputs()})
        print("inputs valid; protocol, script and inputs frozen")
    elif cmd in ("run", "human"):
        {"run": run, "human": human}[cmd]()
    else:
        sys.exit(__doc__)
