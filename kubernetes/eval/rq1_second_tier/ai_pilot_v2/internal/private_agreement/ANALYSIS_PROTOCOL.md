# Analysis protocol: agreement between Judge A and Judge B

PRIVATE folder. Do not show it to A1, A2 or an adjudicator before their labels are final.

Written on 2026-12-23 and frozen, together with `tools/agreement.py`, by hash in `frozen.json` before the two judges' labels were compared. The script
refuses to run if either file or any input changes. **Disclosure:** Judge A's own label counts were already known to the analyst from the private Judge A
report. No Judge B label and no joint result had been seen.

Neither judge is ground truth. Results are called agreement, never accuracy, precision or recall.

## Data

- One observation = one scenario x one unit, judged by both. Inputs: `judgments/judge_a.jsonl`, `judge_b.jsonl` (1,479 each).
- Categories: `must_update_T1`, `must_update_T2`, `should_review`, `not_affected`, `cannot_judge`.
- A mixed-role unit counts once, as T1. Mixed-role agreement is reported on its own.
- T2_explicit / T2_implicit is a property of the **unit** (does its text contain the listed identifier or alias), so two judges cannot disagree on it. What can
  differ is the quoted evidence; that is listed as `t2_evidence_differs`.

## Populations

| Population | Scenarios | Units | Independent facts | Role |
|---|---|---|---|---|
| primary | 10 | 941 | 10 | main result; the only one people will validate |
| secondary | 6 | 538 | 6 | AI-only |
| combined | 16 | 1,479 | 10 | descriptive, asked for by the research lead; never used for acceptance |

The 6 secondary scenarios repeat facts and units of the primary ones. The combined figure is not based on 16 independent facts.

## Metrics

N units, confusion matrix with Judge A in rows and Judge B in columns.

- **Raw agreement:** diagonal / N.
- **Cohen's kappa:** (po - pe) / (1 - pe), pe from the two judges' own marginals. Undefined if pe = 1.
- **Krippendorff's alpha, nominal, two coders:** 1 - Do / De, Do = 1 - po, De = 1 - sum n_c(n_c - 1) / (n(n - 1)), n = 2N, n_c = pooled count. Undefined if De = 0.
- **Positive specific agreement (PSA)** of a category: 2a / (2a + b + c). Undefined if neither judge used it.
- **Negative specific agreement (NSA):** 2d / (2d + b + c).
- **Five-category analysis:** every unit, `cannot_judge` is its own category. Sensitivity: units with any `cannot_judge` removed.
- **Impact (binary):** T1 or T2 against should_review or not_affected. Units with any `cannot_judge` are removed. Sensitivity: count them as impact, and as no impact.
- **Tier:** only among units that both judges called must_update: raw agreement and kappa of T1 against T2. This separates finding an impact from naming its tier.
- **Per category:** counts for each judge, both, A only, B only, PSA, and the number of facts where either judge used it. T2_explicit is T2 within units whose text has
  the identifier; T2_implicit is T2 within the others.
- An undefined metric is written as `undefined`, never as 0.

## Uncertainty

- Cluster bootstrap: facts are drawn with replacement, with all their scenarios and units. 10,000 draws, seed 20261221, percentile 95% interval.
- No interval is given when the metric is undefined in more than 5% of the draws.
- A category is marked **sparse** when either judge used it in fewer than 5 facts or in fewer than 10 units. Sparse results are not interpreted.
- Also reported: values per fact (median, minimum, maximum) and the range when one fact is left out.
- With 10 (or 6) facts, percentile intervals are usually too narrow. No significance test is made.

## Disagreements

Listed, not resolved: T1/T2; must_update/not_affected; must_update/should_review; should_review/not_affected; any `cannot_judge`; different mixed-role flag;
different T2 evidence type.

A direction (A says X, B says Y) is called a **possible systematic difference** if it has at least 5 units in at least 3 facts of the primary population, and the
opposite direction has at most one third as many. This is a prompt for review, not a finding about which judge is right.

Exploratory only: primary disagreements are also counted by unit type, by whether the text has the identifier, and by the lower confidence of the two judges.

## Provisional consensus

Order of the rules: labels differ -> `disagreement_requires_review`; either judge set mixed-role -> `mixed_role_requires_adjudication`; both `cannot_judge` ->
`agreed_cannot_judge_unresolved`; otherwise `agreed_<category>`. Every row is marked provisional, not human-validated and not ground truth.

## Human validation design

The report compares the full design with a sampled one. The sampled one is a proposal only: all primary units where either judge flagged something or the judges
differ, plus 150 agreed not_affected units, allocated over facts in proportion with at least 5 per fact. No sample is drawn.

## Changes

None after the freeze. A correction needs a new protocol file with the reason.
