# Agreement between Judge A and Judge B: PRIVATE

**Not for A1, A2 or an adjudicator before their own labels are final. Never copy it into a package.**

Judge A: `claude-opus-5-6`. Judge B: `gpt-6.3-astra`. Method: `ANALYSIS_PROTOCOL.md`, frozen before the comparison. Agreement between two AI models is not accuracy: both can be wrong in the same way. Values are pooled over units; brackets hold the 95% interval from resampling facts.

## Primary: 10 scenarios, 941 units, 10 independent facts

The judges differ on 29 of 941 units (3.1%): 8 on whether there is an impact, 5 only on the tier. At least one judge answered cannot_judge on 0.

| Analysis | Raw | Cohen's kappa | Krippendorff's alpha | PSA | NSA |
|---|---|---|---|---|---|
| Five categories | 0.969 (0.949 to 0.988) | 0.813 (0.660 to 0.930) | 0.813 (0.660 to 0.930) | - | - |
| Without cannot_judge | 0.969 (0.949 to 0.988) | 0.813 (0.660 to 0.930) | 0.813 (0.660 to 0.930) | - | - |
| Impact, yes or no | 0.992 (0.985 to 0.997) | 0.940 (0.882 to 0.980) | 0.940 (0.882 to 0.980) | 0.944 (0.889 to 0.982) | 0.995 (0.992 to 0.998) |
| Impact, cannot_judge = impact | 0.992 (0.985 to 0.997) | 0.940 (0.882 to 0.980) | 0.940 (0.882 to 0.980) | 0.944 (0.889 to 0.982) | 0.995 (0.992 to 0.998) |
| Impact, cannot_judge = no impact | 0.992 (0.985 to 0.997) | 0.940 (0.882 to 0.980) | 0.940 (0.882 to 0.980) | 0.944 (0.889 to 0.982) | 0.995 (0.992 to 0.998) |
| T1 or T2, both must_update (n = 68) | 0.926 (0.847 to 1.000) | 0.853 (0.686 to 1.000) | - | - | - |

Confusion matrix (rows Judge A, columns Judge B):

| A \ B | must_update_T1 | must_update_T2 | should_review | not_affected | cannot_judge | total |
|---|---|---|---|---|---|---|
| must_update_T1 | 30 | 1 | 0 | 1 | 0 | 32 |
| must_update_T2 | 4 | 33 | 1 | 1 | 0 | 39 |
| should_review | 2 | 2 | 0 | 9 | 0 | 13 |
| not_affected | 0 | 1 | 7 | 849 | 0 | 857 |
| cannot_judge | 0 | 0 | 0 | 0 | 0 | 0 |
| total | 36 | 37 | 8 | 860 | 0 | 941 |

| Category | A | B | Both | A only | B only | PSA | Facts | Sparse |
|---|---|---|---|---|---|---|---|---|
| must_update_T1 | 32 | 36 | 30 | 2 | 6 | 0.882 (0.762 to 0.983) | 10 | no |
| must_update_T2 | 39 | 37 | 33 | 6 | 4 | 0.868 (0.653 to 0.954) | 9 | no |
| should_review | 13 | 8 | 0 | 13 | 8 | 0.000 (0.000 to 0.000) | 5 | no |
| not_affected | 857 | 860 | 849 | 8 | 11 | 0.989 (0.978 to 0.998) | 10 | no |
| cannot_judge | 0 | 0 | 0 | 0 | 0 | undefined | 0 | yes |
| T2_explicit | 37 | 34 | 31 | 6 | 3 | 0.873 (0.632 to 0.962) | 7 | no |
| T2_implicit | 2 | 3 | 2 | 0 | 1 | 0.800 (no interval) | 2 | yes |
| mixed_role | 0 | 2 | 0 | 0 | 2 | 0.0 | 1 | yes |

Per fact (median, lowest, highest) and range when one fact is left out:

| Metric | Median | Lowest | Highest | Facts with a value | Leave one out |
|---|---|---|---|---|---|
| Five-category kappa | 0.8476 | 0.3139 | 1.0 | 10 | 0.776 to 0.8558 |
| Impact kappa | 0.9556 | 0.7403 | 1.0 | 10 | 0.926 to 0.952 |
| Impact PSA | 0.9615 | 0.75 | 1.0 | 10 | 0.931 to 0.9559 |
| T2 PSA | 0.8 | 0.0 | 1.0 | 9 | 0.8148 to 0.8919 |

## Secondary: 6 scenarios, 538 units, 6 independent facts

The judges differ on 15 of 538 units (2.8%): 3 on whether there is an impact, 2 only on the tier. At least one judge answered cannot_judge on 0.

| Analysis | Raw | Cohen's kappa | Krippendorff's alpha | PSA | NSA |
|---|---|---|---|---|---|
| Five categories | 0.972 (0.949 to 0.989) | 0.858 (0.724 to 0.949) | 0.858 (0.723 to 0.949) | - | - |
| Without cannot_judge | 0.972 (0.949 to 0.989) | 0.858 (0.724 to 0.949) | 0.858 (0.723 to 0.949) | - | - |
| Impact, yes or no | 0.994 (0.987 to 1.000) | 0.967 (0.928 to 1.000) | 0.967 (0.928 to 1.000) | 0.970 (0.935 to 1.000) | 0.997 (0.993 to 1.000) |
| Impact, cannot_judge = impact | 0.994 (0.987 to 1.000) | 0.967 (0.928 to 1.000) | 0.967 (0.928 to 1.000) | 0.970 (0.935 to 1.000) | 0.997 (0.993 to 1.000) |
| Impact, cannot_judge = no impact | 0.994 (0.987 to 1.000) | 0.967 (0.928 to 1.000) | 0.967 (0.928 to 1.000) | 0.970 (0.935 to 1.000) | 0.997 (0.993 to 1.000) |
| T1 or T2, both must_update (n = 49) | 0.959 (0.915 to 1.000) | 0.918 (0.830 to 1.000) | - | - | - |

Confusion matrix (rows Judge A, columns Judge B):

| A \ B | must_update_T1 | must_update_T2 | should_review | not_affected | cannot_judge | total |
|---|---|---|---|---|---|---|
| must_update_T1 | 22 | 0 | 0 | 0 | 0 | 22 |
| must_update_T2 | 2 | 25 | 2 | 0 | 0 | 29 |
| should_review | 1 | 0 | 0 | 3 | 0 | 4 |
| not_affected | 0 | 0 | 7 | 476 | 0 | 483 |
| cannot_judge | 0 | 0 | 0 | 0 | 0 | 0 |
| total | 25 | 25 | 9 | 479 | 0 | 538 |

| Category | A | B | Both | A only | B only | PSA | Facts | Sparse |
|---|---|---|---|---|---|---|---|---|
| must_update_T1 | 22 | 25 | 22 | 0 | 3 | 0.936 (0.878 to 1.000) | 6 | no |
| must_update_T2 | 29 | 25 | 25 | 4 | 0 | 0.926 (0.833 to 0.988) | 6 | no |
| should_review | 4 | 9 | 0 | 4 | 9 | 0.000 (0.000 to 0.000) | 5 | no |
| not_affected | 483 | 479 | 476 | 7 | 3 | 0.990 (0.975 to 0.998) | 6 | no |
| cannot_judge | 0 | 0 | 0 | 0 | 0 | undefined | 0 | yes |
| T2_explicit | 26 | 22 | 22 | 4 | 0 | 0.917 (0.778 to 0.987) | 4 | yes |
| T2_implicit | 3 | 3 | 3 | 0 | 0 | 1.000 (no interval) | 2 | yes |
| mixed_role | 0 | 2 | 0 | 0 | 2 | 0.0 | 2 | yes |

Per fact (median, lowest, highest) and range when one fact is left out:

| Metric | Median | Lowest | Highest | Facts with a value | Leave one out |
|---|---|---|---|---|---|
| Five-category kappa | 0.8776 | 0.5658 | 1.0 | 6 | 0.8134 to 0.9106 |
| Impact kappa | 1.0 | 0.8834 | 1.0 | 6 | 0.9553 to 0.9854 |
| Impact PSA | 1.0 | 0.8889 | 1.0 | 6 | 0.9589 to 0.9867 |
| T2 PSA | 0.9545 | 0.6667 | 1.0 | 6 | 0.875 to 0.9524 |

## Combined: 16 scenarios, 1479 units, 10 independent facts

Descriptive only. The secondary scenarios repeat facts and units of the primary ones.

The judges differ on 44 of 1479 units (3.0%): 11 on whether there is an impact, 7 only on the tier. At least one judge answered cannot_judge on 0.

| Analysis | Raw | Cohen's kappa | Krippendorff's alpha | PSA | NSA |
|---|---|---|---|---|---|
| Five categories | 0.970 (0.954 to 0.984) | 0.831 (0.711 to 0.918) | 0.831 (0.711 to 0.918) | - | - |
| Without cannot_judge | 0.970 (0.954 to 0.984) | 0.831 (0.711 to 0.918) | 0.831 (0.711 to 0.918) | - | - |
| Impact, yes or no | 0.993 (0.987 to 0.998) | 0.951 (0.909 to 0.984) | 0.951 (0.909 to 0.984) | 0.955 (0.915 to 0.985) | 0.996 (0.993 to 0.999) |
| Impact, cannot_judge = impact | 0.993 (0.987 to 0.998) | 0.951 (0.909 to 0.984) | 0.951 (0.909 to 0.984) | 0.955 (0.915 to 0.985) | 0.996 (0.993 to 0.999) |
| Impact, cannot_judge = no impact | 0.993 (0.987 to 0.998) | 0.951 (0.909 to 0.984) | 0.951 (0.909 to 0.984) | 0.955 (0.915 to 0.985) | 0.996 (0.993 to 0.999) |
| T1 or T2, both must_update (n = 117) | 0.940 (0.884 to 1.000) | 0.880 (0.766 to 1.000) | - | - | - |

Confusion matrix (rows Judge A, columns Judge B):

| A \ B | must_update_T1 | must_update_T2 | should_review | not_affected | cannot_judge | total |
|---|---|---|---|---|---|---|
| must_update_T1 | 52 | 1 | 0 | 1 | 0 | 54 |
| must_update_T2 | 6 | 58 | 3 | 1 | 0 | 68 |
| should_review | 3 | 2 | 0 | 12 | 0 | 17 |
| not_affected | 0 | 1 | 14 | 1325 | 0 | 1340 |
| cannot_judge | 0 | 0 | 0 | 0 | 0 | 0 |
| total | 61 | 62 | 17 | 1339 | 0 | 1479 |

| Category | A | B | Both | A only | B only | PSA | Facts | Sparse |
|---|---|---|---|---|---|---|---|---|
| must_update_T1 | 54 | 61 | 52 | 2 | 9 | 0.904 (0.821 to 0.983) | 10 | no |
| must_update_T2 | 68 | 62 | 58 | 10 | 4 | 0.892 (0.739 to 0.963) | 9 | no |
| should_review | 17 | 17 | 0 | 17 | 17 | 0.000 (0.000 to 0.000) | 7 | no |
| not_affected | 1340 | 1339 | 1325 | 15 | 14 | 0.989 (0.981 to 0.996) | 10 | no |
| cannot_judge | 0 | 0 | 0 | 0 | 0 | undefined | 0 | yes |
| T2_explicit | 63 | 56 | 53 | 10 | 3 | 0.891 (0.694 to 0.969) | 7 | no |
| T2_implicit | 5 | 6 | 5 | 0 | 1 | 0.909 (0.000 to 1.000) | 3 | yes |
| mixed_role | 0 | 4 | 0 | 0 | 4 | 0.0 | 3 | yes |

Per fact (median, lowest, highest) and range when one fact is left out:

| Metric | Median | Lowest | Highest | Facts with a value | Leave one out |
|---|---|---|---|---|---|
| Five-category kappa | 0.8558 | 0.3139 | 1.0 | 10 | 0.7904 to 0.8568 |
| Impact kappa | 0.9555 | 0.7403 | 1.0 | 10 | 0.9373 to 0.9608 |
| Impact PSA | 0.9615 | 0.75 | 1.0 | 10 | 0.9418 to 0.9637 |
| T2 PSA | 0.8148 | 0.0 | 1.0 | 9 | 0.8372 to 0.9126 |

## Disagreements

One unit can have several types. Full list: `disagreements.jsonl`. None is resolved.

| Type | Primary | Secondary |
|---|---|---|
| T1_vs_T2 | 5 | 2 |
| mixed_role_differs | 2 | 2 |
| must_update_vs_not_affected | 3 | 0 |
| must_update_vs_should_review | 5 | 3 |
| should_review_vs_not_affected | 16 | 10 |

Primary disagreements per fact: `4933916b` 9, `a13307b7` 8, `c6dd24ec` 5, `86a681c8` 3, `0aecc59d` 2, `0fb785d2` 2.

**Possible systematic differences** (rule in the protocol; primary):

No direction meets the rule.

Where primary disagreements occur:

| Group | Value | Units | Disagreements |
|---|---|---|---|
| unit_type | code_block | 155 | 11 |
| unit_type | list | 137 | 4 |
| unit_type | paragraph | 642 | 13 |
| unit_type | table | 7 | 1 |
| text_has_identifier | False | 751 | 7 |
| text_has_identifier | True | 190 | 22 |
| lowest_confidence | 2 | 3 | 3 |
| lowest_confidence | 3 | 25 | 16 |
| lowest_confidence | 4 | 57 | 10 |
| lowest_confidence | 5 | 856 | 0 |

## Provisional consensus

| Status | Primary | Secondary |
|---|---|---|
| agreed_must_update_T1 | 28 | 20 |
| agreed_must_update_T2 | 33 | 25 |
| agreed_not_affected | 849 | 476 |
| disagreement_requires_review | 29 | 15 |
| mixed_role_requires_adjudication | 2 | 2 |

Nothing here is ground truth. An agreed cannot_judge stays unresolved.

## How far this goes

- There are only 10 independent facts, 6 of them in the secondary set. Intervals from so few facts are usually too narrow, and no significance is claimed.
- Where one category dominates, raw agreement and NSA are high almost by default. Kappa and PSA say more then.
- Rows marked sparse are too small to interpret.
- The pool is enriched, so counts say nothing about how common T1 or T2 is in the whole corpus.
- All scenarios but one show text written by a Claude model, the family of Judge A. One primary scenario shows text by an OpenAI model, the family of Judge B. The effect of the writer cannot be separated from that one fact.
- This comparison cannot show whether DEPENDS helps: no candidate came from a DEPENDS edge.
