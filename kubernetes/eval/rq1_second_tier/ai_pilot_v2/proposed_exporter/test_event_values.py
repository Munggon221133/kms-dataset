"""Regression test for the fact export bug, DEV pilot facts only. Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/ai_pilot_v2/proposed_exporter/test_event_values.py
The DEV filter is dev_facts() of pilot V1: it stops unless facts.jsonl, index.jsonl and splits.json all say DEV. No TEST event is opened."""
import json, os, sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "../../ai_pilot_v1/tools"), os.path.join(HERE, "../../tools")]
from event_values import event_values  # noqa: E402
from pilot import dev_facts, rows  # noqa: E402

def current_export(expected):
    """The expression now in select_facts.py."""
    return next(x["fact"]["new_value"] for x in expected if x["expected_classification"] != "additive")

def ev(i, kind, value):
    return {"event_id": i, "expected_classification": kind, "fact": {"new_value": value}}

# invented fact: the old expression returns the conflicting value, the new one keeps both
fake = [ev("a", "additive", "x"), ev("b", "conflicting", "9090"), ev("c", "superseding", "7070"), ev("d", "superseding", "7070")]
assert current_export(fake) == "9090"
assert event_values(fake) == ("7070", {"b": "9090", "c": "7070", "d": "7070"})
for bad in ([ev("b", "conflicting", "1")], [ev("c", "superseding", "1"), ev("d", "superseding", "2")]):
    try:
        event_values(bad)
    except ValueError:
        continue
    raise AssertionError("two or no superseding values must stop the export")

facts, dev = dev_facts()
scenarios = rows("kubernetes/eval/rq1_second_tier/ai_pilot_v2/internal/facts.jsonl")
wrong = []
for f in facts:
    expected = []
    for e in sorted(f["event_ids"]):
        with open("kubernetes/eval/" + dev[e]["folder"] + "/expected.json", encoding="utf-8") as fh:
            expected.append(json.load(fh))
    assert current_export(expected) == f["new_value"]  # the expression above is the one that made facts.jsonl
    new_value, by_event = event_values(expected)
    if new_value != f["new_value"]:
        wrong.append(f["fact_id"])
    for s in (s for s in scenarios if s["base_fact_id"] == f["fact_id"]):
        assert {by_event[e].rstrip(".") for e in s["value_event_ids"]} == {s["new_value"]}
        assert s["scenario"] != "s1" or s["new_value"] == new_value.rstrip(".")
assert len(facts) == 10 and len(wrong) == 6, wrong
print("ok: 10 DEV facts; the current export has the conflicting value for", len(wrong), "facts, the proposed one for none")
