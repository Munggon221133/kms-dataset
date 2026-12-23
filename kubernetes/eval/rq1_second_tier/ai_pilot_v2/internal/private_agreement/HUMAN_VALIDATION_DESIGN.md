# Human validation: two designs. PRIVATE

It holds counts from the AI judges, so A1, A2 and adjudicators must not see it. Neither design is changed or started here. **Design A stays in force.**

## Workload (each person, 30-60 seconds per unit)

| | Design A: all units | Design B: sample |
|---|---|---|
| Units | 941 | 242 |
| Hours | 7.8-15.7 | 2.0-4.0 |
| Units judged by both | 1882 judgments | 484 judgments |

Adjudication comes on top in both designs.

## Design B in detail (proposal, no sample drawn)

| Stratum | Units | Taken | Inclusion probability | Weight |
|---|---|---|---|---|
| Judges agree on something other than not_affected, or mixed role | 63 | 63 | 1 | 1 |
| Judges disagree | 29 | 29 | 1 | 1 |
| Judges agree on not_affected | 849 | 150 | by fact, below | 1 / probability |

| Fact | Agreed not_affected | Taken | Probability | Weight |
|---|---|---|---|---|
| `0aecc59d` | 68 | 12 | 0.176 | 5.67 |
| `0fb785d2` | 96 | 17 | 0.177 | 5.65 |
| `4933916b` | 88 | 16 | 0.182 | 5.50 |
| `59b9f156` | 70 | 12 | 0.171 | 5.83 |
| `86a681c8` | 89 | 16 | 0.180 | 5.56 |
| `a13307b7` | 99 | 17 | 0.172 | 5.82 |
| `b15560f8` | 78 | 14 | 0.179 | 5.57 |
| `bac3e92b` | 101 | 18 | 0.178 | 5.61 |
| `c6dd24ec` | 82 | 14 | 0.171 | 5.86 |
| `fccfb336` | 78 | 14 | 0.179 | 5.57 |

- **Drawing:** a new fixed seed, without replacement inside each fact; list and hashes frozen before use.
- **Blinding:** same page and evidence; units shuffled inside each scenario; no word about strata, counts or sampling. The research team keeps the strata file. Each scenario shows fewer units than in
  Design A, and annotators may notice that more of them are affected, which can move their threshold.

## What Design B can and cannot show

- **Unweighted results are biased.** Affected units are over-represented. Precision, recall, kappa and prevalence must use the weights (Horvitz-Thompson), with facts resampled for the intervals.
- **Missed units are the weak spot.** Units both judges missed can only appear in the sampled stratum. Finding none among 150 still allows up to 2.0% missed (95% bound, treating units as independent), about 17
  of 849 units. One missed unit found counts 5.5 to 5.9 times, so recall becomes unstable.
- **Units, not facts, are saved.** Both designs have 10 independent facts, and the clustering limits precision in both.
- **The strata come from the AI judges** that are being evaluated. Weights correct the estimate, not the small numbers.
- Weighted human-human kappa is possible but harder to explain than the plain one.

## Comparison

| | Design A | Design B |
|---|---|---|
| Labels independent of the AI judges | fully | labels yes, choice of units no |
| Recall of the AI judges | direct count | weighted estimate with wide interval |
| Finds what both judges missed | yes, in the pool | only by chance |
| Human-human kappa | plain | weighted |
| Reusable for other methods later | yes | limited: unsampled units have no human label |
| Time | higher | lower |

**Suggestion:** keep Design A for this pilot. It tests whether the AI judges can be trusted, and that depends on what both missed. Design B becomes useful for the larger main set, if Design A shows few joint misses. If time is short, a safer
saving is to let both people finish whole scenarios in a random order fixed in advance and report the finished ones only.
