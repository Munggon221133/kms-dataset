# Fact export bug and proposed correction

Status: **proposed, not applied.** No existing tool, dataset file or result was changed.

**Bug.** `tools/select_facts.py` writes one `new_value` per fact and takes it from the first event that is not additive, in event-id order:

```python
"new_value": next((x["fact"]["new_value"] for x in expected
                   if x["expected_classification"] != "additive"), fact["new_value"]),
```

A conflicting event sorts before the superseding ones, so its value is exported. The generator allows the two values to differ on purpose.

**Effect.** For 6 of the 10 DEV pilot facts, `facts.jsonl` holds the conflicting value while the annotation page shows the superseding edit.
Annotators and judges get contradictory input. `../FACT_VALUE_RECONCILIATION.md` lists the facts. The 60 TEST facts are built by the same code, so they
probably have the same error. They were not opened.

**Proposed change.** Import `event_values` from `event_values.py` in `select_facts.py`, and in the row:

```python
new_value, by_event = event_values(expected)
...
"new_value": new_value,
"new_value_by_event": by_event,
```

Tools that judge a conflicting event must then read `new_value_by_event[event_id]`. Annotating one value per fact is not enough: V2's scenarios
(one fact with one new value) solve that for the pilot.

**Test.** `test_event_values.py` reproduces the bug on DEV facts and checks the correction against the V2 scenarios.

**Before applying it, decide:** running `select_facts.py` rewrites `facts.jsonl` for all 70 facts, including the 60 TEST facts, and every file made
from it (candidate pools, annotation pages, prompts) would need a new version. That needs separate approval.
