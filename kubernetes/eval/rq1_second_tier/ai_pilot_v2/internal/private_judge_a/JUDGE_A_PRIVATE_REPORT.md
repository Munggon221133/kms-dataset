# Judge A results: PRIVATE

**Do not open this before your part is done** if you run Judge B, annotate as A1 or A2, or adjudicate. Never copy it into a package.

2026-12-23. One AI judge (`claude-opus-5-6`), no confirmation from another model or a person. These are not ground truth. Counts describe an enriched candidate
pool and say nothing about how common T2 is in the whole corpus.

## Labels

| | Units | T1 | T2 | should_review | not_affected | cannot_judge | mixed |
|---|---|---|---|---|---|---|---|
| Primary | 941 | 32 | 39 | 13 | 857 | 0 | 0 |
| Secondary | 538 | 22 | 29 | 4 | 483 | 0 | 0 |

| Primary scenario | T1 | T2 | T2 explicit / implicit | Pages with T2 | should_review |
|---|---|---|---|---|---|
| `0aecc59d` | 6 | 1 | 1 / 0 | 1 | 0 |
| `0fb785d2` | 2 | 6 | 6 / 0 | 4 | 1 |
| `4933916b` | 2 | 1 | 1 / 0 | 1 | 8 |
| `59b9f156` | 3 | 11 | 11 / 0 | 7 | 0 |
| `86a681c8` | 4 | 1 | 1 / 0 | 1 | 1 |
| `a13307b7` | 2 | 0 | - | 0 | 1 |
| `b15560f8` | 3 | 2 | 0 / 2 | 2 | 0 |
| `bac3e92b` | 4 | 0 | - | 0 | 0 |
| `c6dd24ec` | 3 | 9 | 9 / 0 | 4 | 2 |
| `fccfb336` | 3 | 8 | 8 / 0 | 5 | 0 |

T2 kinds, primary: example_instance 17, procedure_step 10, alias_reference 8, derived_claim 2, precondition 2.

## Findings

- **T2 is almost all explicit:** 37 of 39 primary T2 units contain the old identifier or an alias; only 2 are implicit. Under 10 implicit units, recall on
  implicit T2 stays inconclusive. This limits what the pilot can show about any method that finds dependents without shared words.
- **T2 is concentrated:** 34 of 39 are in four facts, all renamed names or identifiers.
- **Existing labels:** all 25 are judged must_update. 20 are T1; 5 are T2 under the new role rule (they use the name in a step or explanation).
- **Proposed additions:** 12 primary T1 units are not in the existing labels.
- **Random controls:** 0 of 150 primary units that came only from the random pool are flagged.
- **V2's added lexical units:** 7 of the 75 are flagged (2 T1, 2 T2, 3 should_review).
- **DEPENDS:** no pool unit came from a DEPENDS edge, so nothing here speaks for or against it.

## Points to watch

- **Tier stability:** 7 of 538 units got another label in the second scenario. In 2 units of `c6dd24ec` and 1 of `86a681c8` only the tier moved between T1 and T2. Both
  scenarios ask the same tier question there, so this looks like noise in the judge at the T1/T2 border.
- **No mixed-role unit** was marked. Either there are none, or the judge resolves them to one tier. Compare with the other annotators before trusting it.

Details per unit: `../judgments/judge_a.jsonl`, `../analysis/reconciliation.jsonl`. These results must not change the frozen rules.
