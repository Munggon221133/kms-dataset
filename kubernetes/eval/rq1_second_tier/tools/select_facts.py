"""Select pilot (dev) and main (test) facts for the RQ1 second-tier gold set.

Deterministic (seed 20261221). Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/tools/select_facts.py
Writes kubernetes/eval/rq1_second_tier/facts.jsonl
"""
import json, random, collections, os

SEED = 20261221
OUT = "kubernetes/eval/rq1_second_tier/facts.jsonl"
# per fact_type quota; types not listed get 0
PILOT = {"behavior": 3, "default_value": 1, "name_or_identifier": 4, "version": 2}
# Facts used as worked examples in the annotation guideline: never annotated.
# When one is drawn, it is replaced by a fact of REPLACE_TYPE from the same split (seed SEED + 1),
# so the other selections stay as they were.
GUIDELINE_EXAMPLES = {"fact-09a491fe95ae3d6d", "fact-001a037bcc5d6f50"}
REPLACE_TYPE = "name_or_identifier"
MAIN = {"behavior": 12, "default_value": 13, "limit_or_number": 4,          # all of them (oversampled)
        "name_or_identifier": 22, "version": 7, "api_group_or_version": 1, "other": 1}

def main():
    facts = {t["fact_id"]: t for t in map(json.loads, open("data/interim/target_facts.jsonl", encoding="utf-8"))}
    events = [json.loads(l) for l in open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8")]
    by_fact = collections.defaultdict(list)
    for e in events:
        if e["source"] == "synthetic":
            by_fact["fact-" + e["event_id"].split("-")[1]].append(e)
    split_of = {f: evs[0]["split"] for f, evs in by_fact.items()}
    assert all(len({e["split"] for e in evs}) == 1 for evs in by_fact.values())
    rng = random.Random(SEED)
    rng_replace = random.Random(SEED + 1)
    rows = []
    for phase, split, quota in (("pilot", "dev", PILOT), ("main", "test", MAIN)):
        pool = collections.defaultdict(list)
        for f in sorted(by_fact):
            if split_of[f] == split:
                pool[facts[f]["fact_type"]].append(f)
        for ftype, ids in sorted(pool.items()):
            n = min(quota.get(ftype, 0), len(ids))
            chosen = sorted(rng.sample(ids, n)) if n else []
            pool[ftype] = chosen
        n_removed = 0
        for ftype in list(pool):
            n_removed += sum(1 for f in pool[ftype] if f in GUIDELINE_EXAMPLES)
            pool[ftype] = [f for f in pool[ftype] if f not in GUIDELINE_EXAMPLES]
        if n_removed:
            spare = sorted(f for f in by_fact if split_of[f] == split and facts[f]["fact_type"] == REPLACE_TYPE
                           and f not in pool[REPLACE_TYPE] and f not in GUIDELINE_EXAMPLES)
            pool[REPLACE_TYPE] = sorted(pool[REPLACE_TYPE] + rng_replace.sample(spare, n_removed))
        population = collections.Counter(facts[f]["fact_type"] for f in by_fact
                                         if split_of[f] == split and f not in GUIDELINE_EXAMPLES)
        for ftype, chosen in sorted(pool.items()):
            n = len(chosen)
            for f in chosen:
                expected = [json.load(open("kubernetes/eval/" + e["folder"] + "/expected.json", encoding="utf-8"))
                            for e in sorted(by_fact[f], key=lambda e: e["event_id"])]
                fact = next(x["fact"] for x in expected if x.get("fact"))
                rows.append({
                    "fact_id": f.removeprefix("fact-"),
                    "statement": fact["statement"],
                    "old_value": fact["old_value"],
                    "new_value": next((x["fact"]["new_value"] for x in expected
                                       if x["expected_classification"] != "additive"), fact["new_value"]),
                    "fact_type": ftype,
                    "stratum": ftype,
                    "sampling_weight": round(population[ftype] / n, 4),
                    "phase": phase,
                    "split": split,
                    "event_ids": [x["event_id"] for x in expected],
                    "contributor_process": str(facts[f]["contributor_process"]) == "True",
                    "source": "synthetic",
                    "guideline_version": "0.1",
                })
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(collections.Counter((r["phase"], r["fact_type"]) for r in rows))
    print(len(rows), "facts ->", OUT)

if __name__ == "__main__":
    main()
