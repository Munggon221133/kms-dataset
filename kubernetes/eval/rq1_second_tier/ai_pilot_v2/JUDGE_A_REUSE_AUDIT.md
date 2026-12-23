# Reuse of the V1 Judge A judgments

## Result

**None of the 866 V1 judgments can be reused. A complete fresh Judge A pass is needed: 1,479 judgments** (941 primary, 538 secondary). V1 stays as it is.

## Policy

A V1 judgment is reusable only if the judge would receive exactly the same input again: same rubric, same old and new value, same
incoming text, same unit and context. The label is not an input to the decision, so agreeable labels cannot be kept selectively.

For transparency: V1's results were already known when this policy was written. Because it never reads a label and rejects all
judgments alike, that knowledge could not change the outcome.

## Reasons (a judgment can have several)

| Reason | V1 judgments |
|---|---|
| Rubric changed (tier definition, order of steps, new field, examples) | 866 |
| Judged with the conflicting value while the edit showed another one | 521 |
| The fact now has a second scenario that was never judged | 521 |
| No incoming text was shown (`bac3e92b…`) | 77 |
| Labelled T1 or T2, so the new tier rule applies directly | 67 |
| Unit text changed | 0 |

75 units are new and were never judged by V1. Per judgment: `internal/judge_a_reuse.jsonl`.

## Why not keep the "not affected" labels

The new tier rule only concerns must_update units, so keeping the rest looks harmless. It is not: the values and examples also
changed, and a judge labels a unit in the context of its batch. Mixing two rubrics would make agreement with Judge B and the humans impossible
to interpret. `tools/v2.py` refuses V1 answers.

## Running the pass

Done on 2026-12-23 with fresh contexts and no V1 answer: 1,479 of 1,479 valid. Execution record: `internal/judgments/judge_a_execution.json`.
