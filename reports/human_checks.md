# Human checks (2026-11-30)

Each batch was reviewed by one person, using the offline review pages (`annotation/<batch>/review.html`).
Reviewers are anonymised here as H1 and H2. With one reviewer per batch there is **no human–human
agreement figure**. Adding a second reviewer to either batch would give one.

## batch_01h: does the LLM review of commit impact sets hold up? (H1)

30 events (10 each where the Claude reviewers' verdict was gold, rejected or mixed), 119 items:
69 real co-edited documents and 50 decoys. H1 answered all of them: 20 yes, 99 no, 0 unsure.

### Human vs LLM, item level (both gave yes/no)

| Compared with | kappa | Raw agreement | LLM yes / human no | LLM no / human yes |
| --- | --- | --- | --- | --- |
| Claude consensus (A + B adjudicated) | 0.859 | 96.2% (104 items) | 2 | 2 |
| A, Opus | 0.766 | 92.9% | 5 | 3 |
| B, Sonnet | 0.622 | 87.9% | 10 | 4 |
| C, Codex | 0.669 | 89.1% | 11 | 2 |

- **Where they disagree, the LLMs lean towards "yes".** The human applies "needs to change" more
  strictly. Decoys: H1 said yes for 1 of 50, so missed impacts are rare.
- **The LLM verdict predicts the human verdict well.**

| LLM verdict | H1 says the impact is real |
| --- | --- |
| LLM gold | 12 of 14 impact documents |
| LLM rejected | 1 of 22 |
| LLM mixed | 6 of 33 |

- **Event-level verdicts match in 19 of 30 (63%).** Most differences come from the "mixed" group, or
  from H1 being stricter on one document of a multi-document event.
- **In this sample, H1 confirmed 19 of 69 co-edited documents (27.5%) as real impacts.** The sample is
  stratified, so this rate is not the corpus-wide rate. It does agree with the LLM finding that most
  co-edits in a PR are not real impacts.

### Effect on `events.jsonl`

`gold_impact.quality` now comes from the human verdict for these 30 events: **11 gold, 16 rejected**.
The other 3 stay silver because H1 split them. The other 364 events are silver, with
`llm_labels` / `llm_quality` from the Claude reviewers. Answers are in
`annotation/batch_01h_key/adjudicated.jsonl`, and they are re-applied whenever `kmsdata events` runs.

## batch_02: synthetic labels (plan 7.5, H2)

48 events that had passed the 7.4 blind check, 16 per label.

| Label | Label correct | Reads naturally |
| --- | --- | --- |
| additive | 16 / 16 | 16 / 16 |
| superseding | 16 / 16 | 15 / 16 |
| conflicting | 16 / 16 | 15 / 16 |

The two "not natural" items, with H2's notes, paraphrased:
- `syn-337c82f5f47c1050-conflicting`: the back-off is called exponential, but the listed sequence is linear.
- `syn-c3f718334a8bdbd2-superseding`: a v1.21 statement sits inside a v1.20 release-note entry.

Both labels were judged correct, so both records stay. These 48 records now have
`human_verified: true`; the other 267 synthetic events remain `false`.

## Takeaways for the paper

1. Commit co-edits are a weak gold standard for impact: three LLMs and a human agree on this.
2. LLM reviewers can triage impact sets well. The Claude consensus reaches kappa 0.86 with a human,
   but single models are weaker (0.62–0.77) and say "yes" more readily than a person.
3. After the independent-model filter (7.4), the synthetic labels held up fully in a 48-item human
   check (48/48), with 2 stylistic issues.
4. Limitation: one human reviewer per batch, so human–human agreement is unknown.
