"""Test of agreement.py on fabricated labels in a temporary folder. The real judgments are not used. Run from the kms-dataset root."""
import contextlib, csv, io, json, math, os, random, shutil, sys, tempfile
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
import agreement as g  # noqa: E402
from build_gold import kappa, psa  # noqa: E402

# metrics against the repository's kappa and psa, and a direct alpha
rng = random.Random(1)
for _ in range(50):
    ps = [(rng.choice([0, 1, 2, 3, 3, 3, 4]), rng.choice([0, 1, 2, 3, 3, 3, 4])) for _ in range(rng.randint(2, 40))]
    ps = [(a, a if rng.random() < .6 else b) for a, b in ps]
    M = np.zeros((1, 2, 5, 5))
    for a, b in ps:
        M[0, rng.randint(0, 1), a, b] += 1
    s = {k: float(v[0]) for k, v in g.stats(M).items()}
    same = lambda x, y: (y is None and not math.isfinite(x)) or abs(x - y) < 1e-9
    assert same(s["five_category.cohen_kappa"], kappa(ps))
    vals = [x for p in ps for x in p]
    de = sum(x != y for i, x in enumerate(vals) for j, y in enumerate(vals) if i != j) / (len(vals) * (len(vals) - 1))
    assert same(s["five_category.krippendorff_alpha"], 1 - sum(a != b for a, b in ps) / len(ps) / de if de else None)
    dec = [(a < 2, b < 2) for a, b in ps if 4 not in (a, b)]
    assert same(s["impact.cohen_kappa"], kappa(dec) if dec else None) and same(s["impact.psa"], psa(dec))
    for i, c in enumerate(g.CATS):
        assert same(s[f"{c}.psa"], psa([(a == i, b == i) for a, b in ps]))
    assert same(s["impact_cannot_judge_as_impact.psa"], psa([(a in (0, 1, 4), b in (0, 1, 4)) for a, b in ps]))
    both = [p for p in ps if max(p) < 2]
    assert same(s["tier_given_both_must_update.cohen_kappa"], kappa(both))
one = np.zeros((1, 2, 5, 5)); one[0, 0, 3, 3] = 9
s = g.stats(one)
assert np.isnan(s["five_category.cohen_kappa"][0]) and np.isnan(s["must_update_T2.psa"][0]) and g.num(float("nan")) == "undefined"

REAL = g.v2.INT
with tempfile.TemporaryDirectory() as d:
    I = d.replace("\\", "/") + "/"
    for f in ("candidates.jsonl", "facts.jsonl", "lexicon.json", "manifest.json", "batches_r1.json"):
        shutil.copy(REAL + f, I)
    os.makedirs(I + "judgments"); os.makedirs(I + "private_agreement"); os.makedirs(I + "human/judgments")
    shutil.copy(REAL + "private_agreement/ANALYSIS_PROTOCOL.md", I + "private_agreement/")
    g.v2.INT, g.OUT = I, I + "private_agreement/"
    cand = g.v2.rows(I + "candidates.jsonl")
    def label(r):
        t = r.choices(["T1", "T2", "should_review", "not_affected", "cannot_judge"], [2, 3, 2, 20, 1])[0]
        return {"label": "must_update" if t[0] == "T" else t, "tier": t if t[0] == "T" else None, "dependency_kind": "derived_claim" if t == "T2" else None, "mixed_roles": t == "T1" and r.random() < .3}
    base = {(c["fact_id"], c["unit_id"]): label(rng) for c in cand}
    def make(c, who):
        x = base[c["fact_id"], c["unit_id"]] if rng.random() < .8 else label(rng)
        return {"fact_id": c["fact_id"], "unit_id": c["unit_id"], **x, "evidence_span": "x", "justification": "made up", "rationale": "made up", "confidence": rng.randint(1, 5), "judge_model": who,
                "prompt_version": g.v2.VERSION, "content_hash": c["content_hash"]}
    for n in "ab":
        g.v2.write(I + f"judgments/judge_{n}.jsonl", [make(c, "fake-" + n) for c in cand])
    g.v2.dump(g.OUT + "frozen.json", {"sha256": g.inputs()})
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        g.run()
    assert not any(ch.isdigit() for ch in log.getvalue().split("only in")[0])
    A, B = ({(j["fact_id"], j["unit_id"]): j for j in g.v2.rows(I + f"judgments/judge_{n}.jsonl")} for n in "ab")
    m = json.load(open(g.OUT + "agreement_metrics.json", encoding="utf-8"))
    assert [m["populations"][p]["units"] for p in g.POPS] == [941, 538, 1479] and [m["populations"][p]["facts"] for p in g.POPS] == [10, 6, 10]
    diff = {k for k in A if g.cat(A[k]) != g.cat(B[k])}
    D, C = g.v2.rows(g.OUT + "disagreements.jsonl"), g.v2.rows(g.OUT + "provisional_consensus.jsonl")
    assert len(C) == 1479 and sum(c["status"] == "disagreement_requires_review" for c in C) == len(diff) == m["populations"]["combined"]["disagreements"]
    assert diff <= {(x["fact_id"], x["unit_id"]) for x in D} and not any(c["ground_truth"] or c["human_validated"] for c in C)
    for f, n in (("confusion_matrix.csv", 18), ("per_fact_agreement.csv", 26), ("tier_agreement.csv", 24)):
        assert len(list(csv.DictReader(open(g.OUT + f, encoding="utf-8")))) == n, f
    for want in ("already", "changed"):
        if want == "changed":
            open(I + "judgments/judge_b.jsonl", "a").write("\n")
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                g.run()
        except (SystemExit, AssertionError) as e:
            assert want in str(e)
        else:
            raise AssertionError(want)
    try:
        g.human()
    except SystemExit as e:
        assert "not run" in str(e)
    prim = [c for c in cand if c["fact_id"].endswith("-s1")]
    for w in ("A1", "A2"):
        g.v2.write(I + f"human/judgments/{w}.jsonl", [{**make(c, w), "annotator_id": w} for c in prim])
    with contextlib.redirect_stdout(io.StringIO()):
        g.human()
    h = json.load(open(g.OUT + "ai_human_metrics.json", encoding="utf-8"))
    assert h["acceptance"].keys() == {"judge_a", "judge_b"} and h["writer_comparison_usable"] is False
    E = g.v2.rows(g.OUT + "ai_human_false_negatives.jsonl")
    assert sum(e["judge"] == "judge_a" and e["severity"] != "undecided" for e in E) == h["primary"]["judge_a_vs_human_reference"]["must_update"]["fn"]
    if len(sys.argv) > 1:
        shutil.copytree(g.OUT, sys.argv[1], dirs_exist_ok=True)
print("ok: metrics, files, freeze guard, overwrite guard, human guard and human analysis on fabricated labels")
