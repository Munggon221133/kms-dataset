"""Practice set for annotator training: two dev facts that are neither annotated nor guideline examples.

Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/tools/make_practice.py
Writes practice_facts.jsonl and practice_candidates.jsonl (pools P0, P1, P3, P4), then
    python kubernetes/eval/rq1_second_tier/tools/build_annotation_tool.py --phase practice
builds annotation/annotate_practice.html. Practice answers are never used in agreement or gold.
"""
import json, subprocess, sys, os

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import ROOT  # noqa: E402
from select_facts import GUIDELINE_EXAMPLES  # noqa: E402

PRACTICE = ["2ba4e675670cb67a", "e11a0c2d5a976588"]  # label key length; default scheduler name

def main():
    selected = {f["fact_id"] for f in map(json.loads, open(ROOT + "facts.jsonl", encoding="utf-8"))}
    meta = {t["fact_id"]: t for t in map(json.loads, open("data/interim/target_facts.jsonl", encoding="utf-8"))}
    index = [json.loads(l) for l in open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8")]
    rows = []
    for fid in PRACTICE:
        assert fid not in selected and "fact-" + fid not in GUIDELINE_EXAMPLES, fid
        evs = sorted((e for e in index if e["source"] == "synthetic" and e["event_id"].split("-")[1] == fid), key=lambda e: e["event_id"])
        xs = [json.load(open("kubernetes/eval/" + e["folder"] + "/expected.json", encoding="utf-8")) for e in evs]
        fact = xs[0]["fact"]
        rows.append({"fact_id": fid, "statement": fact["statement"], "old_value": fact["old_value"],
                     "new_value": next(x["fact"]["new_value"] for x in xs if x["expected_classification"] != "additive"),
                     "fact_type": meta["fact-" + fid]["fact_type"], "stratum": "practice", "sampling_weight": None,
                     "phase": "practice", "split": evs[0]["split"], "event_ids": [e["event_id"] for e in evs],
                     "contributor_process": False, "source": "synthetic", "guideline_version": "0.1"})
    with open(ROOT + "practice_facts.jsonl", "w", encoding="utf-8", newline="\n") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    tools = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(tools, "build_pool.py"), "--facts", ROOT + "practice_facts.jsonl",
                    "--out", ROOT + "practice_candidates.jsonl"], check=True)
    subprocess.run([sys.executable, os.path.join(tools, "build_annotation_tool.py"), "--phase", "practice"], check=True)

if __name__ == "__main__":
    main()
