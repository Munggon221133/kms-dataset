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
    rows = []
    for phase, split, quota in (("pilot", "dev", PILOT), ("main", "test", MAIN)):
        pool = collections.defaultdict(list)
        for f in sorted(by_fact):
            if split_of[f] == split:
                pool[facts[f]["fact_type"]].append(f)
        for ftype, ids in sorted(pool.items()):
            n = min(quota.get(ftype, 0), len(ids))
            chosen = sorted(rng.sample(ids, n)) if n else []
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
                    "sampling_weight": round(len(ids) / n, 4),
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
