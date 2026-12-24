"""Conflicting-value round (TEST): labels for the conflicting events of the 60 main facts.

The main round judged one value per fact, the superseding one. A conflicting event that gives the same value reuses
those labels (internal/reuse_events.jsonl, no judging). One that gives another value is a new scenario
`<fact>-c<n>`: labels do not carry over between values, so its units are judged again under that value. Judged per
scenario: every unit of the fact that got anything but not_affected before (ai_main_v1 consensus, ai_samepage_v1
Judge A) and CONTROLS units both judges called not_affected. The controls test the assumption that a unit not
affected under one value is not affected under the other; every other unit keeps counting as not affected.
Built with the pilot's code, rubric and batch format, unchanged. Run from the kms-dataset root:
    conflict.py build | check | import --judge judge_a --model claude-opus-5-6 | analyze | consensus | controls
`freeze`, `check_round`, `use`, `build_round` and `controls` are shared with ai_test_ext_v1 and ai_test_ext_conflict_v1. Labels are provisional: never accuracy.
"""
import argparse, collections, json, os, random, shutil, sys, time

BASE = "kubernetes/eval/rq1_second_tier/"
OUT = BASE + "ai_conflict_v1/"
MAIN, SAME = BASE + "ai_main_v1/internal/", BASE + "ai_samepage_v1/internal/"
CONTROLS = 15
PAGE = 6000  # characters of a page shown when no block states the value word for word
FLAG, CONTROL = "P14_prior_flag", "P15_prior_negative"
sys.dont_write_bytecode = True
sys.path[:0] = [BASE + "ai_main_v1/tools"]
import main  # noqa: E402  (brings v2, build_pool and build_annotation_tool onto the path)
from main import build_annotation_tool, build_pool, norm, rows, v2, write, SEED  # noqa: E402


def key(value):
    return " ".join(v2.norm_value(value).replace("`", "").lower().split())


def group_values(events, judged_value):
    """Conflicting events of one fact: (ids that give the judged value, {other value: ids})."""
    same, other = [], collections.defaultdict(list)
    for e, value in sorted(events.items()):
        (same if key(value) == key(judged_value) else other[v2.norm_value(value)]).append(e)
    return same, dict(other)


def pick(prior, rng):
    """prior: unit -> True when it was flagged before. All flagged units, plus CONTROLS of the others."""
    flagged = sorted(u for u, f in prior.items() if f)
    rest = sorted(u for u, f in prior.items() if not f)
    return flagged, rng.sample(rest, min(CONTROLS, len(rest)))


def candidate(byid, s, u, pool):
    ov = norm(s["old_value"])
    return {"fact_id": s["fact_id"], "unit_id": u, "doc_id": byid[u]["doc_id"], "unit_type": byid[u]["unit_type"],
            "content_hash": byid[u]["content_hash"], "in_old_gold": False, "pool_sources": [{"pool": pool}],
            "lexical": "exact" if ov in norm(v2.plain(byid[u])) else None, "base_fact_id": s["base_fact_id"]}


def freeze(out, name, scen, cand, sources, extra=None):
    """Write the frozen package of a round: facts, candidates in a shuffled order, identical batches for both judges."""
    internal = out + "internal/"
    if os.path.exists(internal + "manifest.json"):
        sys.exit(f"{name} is frozen: internal/manifest.json exists")
    per = collections.defaultdict(list)
    for c in cand:
        per[c["fact_id"]].append(c)
    cand = []
    for fid, cs in per.items():
        order = list(range(1, len(cs) + 1))
        random.Random(f"{SEED}-{name}-order-{fid}").shuffle(order)
        cand += [{**c, "display_order": o, "pool_version": name} for c, o in zip(cs, order)]
    scen = [{**s, "phase": name} for s in scen if s["fact_id"] in per]
    os.makedirs(internal, exist_ok=True)
    shutil.copy(BASE + "ai_pilot_v2/internal/llm_annotator_v2.md", internal + "llm_annotator_v2.md")  # same rubric, byte for byte
    write(internal + "facts.jsonl", scen)
    write(internal + "candidates.jsonl", cand)
    build_pool.ROOT = build_annotation_tool.ROOT = v2.INT = internal
    data, _, _ = build_annotation_tool.load_phase(name)
    by = {s["fact_id"]: s for s in scen}
    for f in data:
        f.update(diff=by[f["fact_id"]]["evidence"], trigger_doc="", event_types=[])
    assert [f["fact_id"] for f in data] == [s["fact_id"] for s in scen] and all(f["items"] for f in data)
    man = v2.batches(data, out + "packages/judge_a/batches/")
    assert man == v2.batches(data, out + "judge_b_blind_export/batches/")
    v2.dump(internal + "batches_r1.json", man)
    for j in ("judge_a", "judge_b"):
        os.makedirs(out + f"answers/{j}", exist_ok=True)
    pilot = BASE + "ai_pilot_v2/"  # Judge B gets the pilot's instruction, guideline text and answer schema unchanged
    for x in ("00_INSTRUCTIONS.md", "01_ANNOTATION_GUIDELINES.md", "output_schema.json"):
        shutil.copy(pilot + "judge_b_blind_export/" + x, out + "judge_b_blind_export/" + x)
    os.makedirs(internal + "judge_b_codex", exist_ok=True)
    shutil.copy(pilot + "internal/judge_b_codex/instruction.txt", internal + "judge_b_codex/instruction.txt")
    files = ["internal/llm_annotator_v2.md", "internal/facts.jsonl", "internal/candidates.jsonl", "internal/batches_r1.json",
             "internal/judge_b_codex/instruction.txt", "judge_b_blind_export/output_schema.json"]
    v2.dump(internal + "manifest.json", {
        "round": name, "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seed": SEED, "split": "test",
        "scenarios": [s["fact_id"] for s in scen], "candidates": len(cand), "batches": len(man), "prompt_version": v2.VERSION,
        "pools": dict(collections.Counter(p["pool"] for c in cand for p in c["pool_sources"])), **(extra or {}),
        "sha256": {d: v2.file_sha(out + d) for d in files},
        "source_sha256": {p: v2.file_sha(p) for p in [*sources, "data/processed/k8s/units.jsonl"]}})
    print(json.dumps({"scenarios": len(scen), "candidates": len(cand), "batches": len(man)}))


def use(out):
    """Point the pilot's code at a round's folder; its import, analysis and Judge B runner read these names."""
    v2.OUT, v2.INT, v2.PKG, v2.EXPORT = out, out + "internal/", out + "packages/", out + "judge_b_blind_export/"
    v2.BATCHES = {"judge_a": out + "packages/judge_a/batches/", "judge_b": out + "judge_b_blind_export/batches/"}
    main.INT = out + "internal/"  # main.consensus reads and writes under INT


def check_round(out):
    """The frozen package is intact, the same for both judges, TEST only, and shows no judge where a unit came from."""
    internal = out + "internal/"
    with open(internal + "manifest.json", encoding="utf-8") as fh:
        man = json.load(fh)
    for d, h in {**{out + d: h for d, h in man["sha256"].items()}, **man["source_sha256"]}.items():
        assert v2.file_sha(d) == h, f"{d} changed after freezing"
    with open(internal + "batches_r1.json", encoding="utf-8") as fh:
        batches = json.load(fh)
    cand = {(c["fact_id"], c["unit_id"]): c for c in rows(internal + "candidates.jsonl")}
    seen = [(m["fact_id"], u) for m in batches.values() for u in m["unit_ids"]]
    assert sorted(seen) == sorted(cand) and len(set(seen)) == len(seen), "batches and candidates differ"
    test = {e["event_id"] for e in rows("kubernetes/eval/incoming_documents/index.jsonl") if e["split"] == "test"}
    with open("kubernetes/eval/splits.json", encoding="utf-8") as fh:
        test &= set(json.load(fh)["k8s_synthetic_events"]["test"])
    for s in rows(internal + "facts.jsonl"):
        assert s["split"] == "test" and set(s["event_ids"]) <= test, f"{s['fact_id']} is not verifiably TEST"
    hidden = {p["pool"] for c in cand.values() for p in c["pool_sources"]} | {"pool_sources", "in_old_gold", "random control"}
    for name, m in batches.items():
        a_, b_ = (out + f + name + ".md" for f in ("packages/judge_a/batches/", "judge_b_blind_export/batches/"))
        assert v2.file_sha(a_) == v2.file_sha(b_) == m["sha256"], f"{name} was edited after freezing"
        with open(a_, encoding="utf-8") as fh:
            text = fh.read()
        assert not [h for h in hidden if h in text], f"{name} shows a pool name"
    print(json.dumps({"ok": True, "scenarios": len(man["scenarios"]), "units": len(seen), "batches": len(batches)}))


def events_of(fact, index):
    """event -> stated value, for the conflicting events of a fact; and event -> document text."""
    values, docs = {}, {}
    for e in fact["event_ids"]:
        if index[e]["expected_classification"] != "conflicting":
            continue
        folder = "kubernetes/eval/" + index[e]["folder"]
        with open(folder + "/expected.json", encoding="utf-8") as fh:
            values[e] = json.load(fh)["fact"]["new_value"]
        with open(folder + "/document.md", encoding="utf-8") as fh:
            docs[e] = fh.read()
    return values, docs


def scenario(f, n, value, ids, docs):
    evidence = v2.excerpt(docs[ids[0]], value)
    literal = bool(evidence.strip())
    if not literal:  # the page paraphrases the value: show the page itself, without front matter
        evidence = docs[ids[0]].split("---", 2)[-1].strip()[:PAGE]
    assert evidence, (f["fact_id"], value)
    return {**f, "fact_id": f"{f['base_fact_id']}-c{n}", "scenario": f"c{n}", "priority": "primary", "new_value": value,
            "value_event_ids": ids, "event_ids": ids, "evidence": evidence, "evidence_from": ids[0],
            "scenario_from": "conflicting", "value_literal_in_evidence": literal}


def build_round(out, name, base, facts, prior, sources):
    """base: fact id -> fact with all its events; facts: the judged scenarios; prior: scenario -> unit -> flagged before."""
    index = {e["event_id"]: e for e in rows("kubernetes/eval/incoming_documents/index.jsonl")}
    byid = v2.load_units()
    scen, cand, reuse = [], [], []
    for f in facts:
        values, docs = events_of(base[f["base_fact_id"]], index)
        values = {e: v for e, v in values.items() if e not in f["value_event_ids"]}
        same, other = group_values(values, f["new_value"])
        reuse += [{"fact_id": f["fact_id"], "event_id": e} for e in same]
        for n, (value, ids) in enumerate(sorted(other.items()), 1):
            s = scenario(f, n, value, ids, docs)
            flagged, controls = pick(prior[f["fact_id"]], random.Random(f"{SEED}-conflict-controls-{s['fact_id']}"))
            scen.append(s)
            cand += [candidate(byid, s, u, FLAG) for u in flagged] + [candidate(byid, s, u, CONTROL) for u in controls]
    os.makedirs(out + "internal", exist_ok=True)
    write(out + "internal/reuse_events.jsonl", reuse)
    freeze(out, name, scen, cand, sources, {"reuse_events": len(reuse)})


def build(a):
    prior = collections.defaultdict(dict)  # judged scenario -> unit -> flagged before
    for r in rows(MAIN + "private_agreement/provisional_consensus.jsonl"):
        prior[r["fact_id"]][r["unit_id"]] = r["status"] != "agreed_not_affected"
    for j in rows(SAME + "judgments/judge_a.jsonl"):
        if j["fact_id"] in prior and j["label"] != "not_affected":
            prior[j["fact_id"]][j["unit_id"]] = True  # the other same-page units are never a control: one judge only
    sources = [MAIN + "facts.jsonl", MAIN + "private_agreement/provisional_consensus.jsonl", SAME + "judgments/judge_a.jsonl"]
    build_round(OUT, "ai_conflict_v1", {f["fact_id"]: f for f in rows(BASE + "facts.jsonl") if f["phase"] == "main"},
                rows(MAIN + "facts.jsonl"), prior, sources)


def controls(out=OUT):
    """Share of the controls each judge now calls must_update: the test of the carry-over assumption."""
    pool = {(c["fact_id"], c["unit_id"]): c["pool_sources"][0]["pool"] for c in rows(out + "internal/candidates.jsonl")}
    for j in ("judge_a", "judge_b"):
        p = out + f"internal/judgments/{j}.jsonl"
        if os.path.exists(p):
            got = collections.Counter((pool[r["fact_id"], r["unit_id"]], r["label"]) for r in rows(p))
            n = sum(v for (k, _), v in got.items() if k == CONTROL)
            print(j, {f"{k} {lab}": v for (k, lab), v in sorted(got.items())},
                  "controls must_update:", f"{got[CONTROL, 'must_update']}/{n}")


def _selftest():
    same, other = group_values({"e1": "`48h`.", "e2": "72h", "e3": "72h", "e4": "48H"}, "48h")
    assert same == ["e1", "e4"] and other == {"72h": ["e2", "e3"]}  # code marks, case and a sentence period are not a new value
    flagged, ctl = pick({f"u{i}": i < 3 for i in range(40)}, random.Random(1))
    assert flagged == ["u0", "u1", "u2"] and len(ctl) == CONTROLS and not set(ctl) & set(flagged)
    assert pick({"u0": True, "u1": False}, random.Random(1)) == (["u0"], ["u1"])  # fewer negatives than CONTROLS
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("build", "check", "analyze", "consensus", "controls", "selftest"):
        sub.add_parser(c)
    i = sub.add_parser("import")
    i.add_argument("--judge", required=True, choices=["judge_a", "judge_b"])
    i.add_argument("--model", required=True)
    args = ap.parse_args()
    if args.cmd not in ("build", "selftest"):
        use(OUT)
    {"build": build, "check": lambda a: check_round(OUT), "import": v2.import_, "analyze": v2.analyze,
     "consensus": main.consensus, "controls": lambda a: controls(), "selftest": lambda a: _selftest()}[args.cmd](args)
