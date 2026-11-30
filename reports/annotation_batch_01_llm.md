# Phase 6 batch_01: review by LLM agents (instead of people)

At the researcher's request (2026-11-30), the Phase 6 human review was carried out by two LLM
reviewer agents. **These labels are not human labels.** They are stored as
`gold_impact.llm_labels` / `gold_impact.llm_quality`; `gold_impact.quality` stays `silver` for all
394 events. Machine-readable numbers: `reports/annotation_batch_01_llm.json`.

## Setup

| | Reviewer A | Reviewer B |
| --- | --- | --- |
| Model | Claude Opus (subagent) | Claude Sonnet (subagent) |
| Prompt | `annotation/LLM_REVIEWER_BRIEF.md` (v1) + `annotation/GUIDELINES.md` | same |
| Work split | 11 agents (pilot 001–005, then ranges of 15 events) | same ranges |
| Answers | `annotation/batch_01/answers_llm_reviewer_A.csv` | `..._reviewer_B.csv` |

- Each agent saw only the guidelines and the event files in its range. The key
  (`annotation/batch_01_key/`) was not given to any agent.
- Merging matched answers to `items.jsonl` by `item_id`: 541/541 items answered by both reviewers,
  with no unknown, duplicate or invalid rows.
- Token use, as reported by the agents: about 2.83 million in total (about 1.40M A, 1.43M B incl. pilot).

### Deviations from the brief, as reported by the agents

- One reviewer-B agent (events 006–020) and one (096–110) listed their own output folder, which shows
  file names of reviewer B's other CSVs. Neither opened them.
- The reviewer-A agent for 141–150 ran a search pattern that also matched event 140 and saw about 2 KB
  of item headings from it. Event 140 was also reviewed by reviewer A, by another agent. Neither
  reviewer saw the key or the other reviewer's answers.

## Results

| Measure | Value |
| --- | --- |
| Cohen's kappa, yes/no/unsure (541 items) | 0.789 |
| Cohen's kappa, yes/no only (509 items) | 0.908 |
| Impact documents: agreed yes / agreed no / disputed | 110 / 146 / 43 |
| Impact documents confirmed (agreed yes among agreed) | 43.0% |
| Decoys: agreed yes / agreed no / disputed | 2 / 234 / 6 |
| Decoys that should also have changed (agreed yes among agreed) | 0.8% |
| Events `llm_quality`: gold / rejected / silver (mixed or disputed) | 55 / 55 / 40 |

Per reviewer:

| | impact yes | impact no | impact unsure | decoy yes | decoy no | decoy unsure |
| --- | --- | --- | --- | --- | --- | --- |
| A (Opus) | 128 | 152 | 19 | 6 | 236 | 0 |
| B (Sonnet) | 125 | 163 | 11 | 2 | 236 | 4 |

Impact documents by how much they changed in the commit (adjudicated label):

| changed tokens in that document | yes | no | disputed | yes rate (of agreed) |
| --- | --- | --- | --- | --- |
| <= 5 | 20 | 34 | 5 | 37% |
| 6–20 | 20 | 30 | 14 | 40% |
| 21–100 | 33 | 66 | 17 | 33% |
| > 100 | 37 | 16 | 7 | 70% |

## What this means for the dataset (to be confirmed by the researcher)

1. **The silver assumption is weak.** Only about 43% of co-edited documents were judged to need the
   change because of the trigger. Most co-edits in a PR are parallel independent edits: typo sweeps,
   link sweeps, formatting. Using `doc_ids` as the gold impact set unfiltered would count many
   correct system answers as misses and many unrelated edits as required.
2. **Missed impacts look rare.** Decoys (linked to the trigger but not edited) were almost never judged
   to need a change (0.8%), so the commit under-reports little among directly linked documents.
3. **Large edits are more reliable.** Impact documents with > 100 changed tokens were confirmed 70% of the time.
4. **Candidates for an evaluation subset:** 55 events with `llm_quality: gold`, or per-document
   labels from `llm_labels` (110 confirmed impact documents over 95 events with at least one).
5. **Agreement is high, but this is not evidence of correctness.** Both reviewers are Claude models
   working from the same guidelines, so their errors are probably correlated. A human check of a
   subset (for example 30 events) would give an LLM-vs-human agreement figure for the paper.
6. If the system under test uses Claude, using Claude labels as the reference is circular; report
   this as a limitation or have people check the evaluation subset.

## Third reviewer from another model family (Codex), added 2026-11-30

Reviewer C: OpenAI Codex with prompt `prompts/codex_phase6_review_v1.md`; the model version was not
recorded. It answered all 541 items: no missing, unknown, duplicate or invalid rows. Answers are in
`annotation/batch_01/answers_llm_reviewer_C.csv`. The stored `llm_labels` / `llm_quality` still come
from A + B only.

| Pair | kappa yes/no/unsure | kappa yes/no | raw agreement (yes/no) |
| --- | --- | --- | --- |
| A (Opus) – B (Sonnet) | 0.789 | 0.908 | 96.7% |
| A (Opus) – C (Codex) | 0.728 | 0.783 | 91.4% |
| B (Sonnet) – C (Codex) | 0.708 | 0.763 | 90.8% |

- **C against the 492 items where A and B agree (yes/no):** C agrees on 461 of 492, kappa 0.832.
- **Impact documents confirmed:** A 45.7%, B 43.4%, C 48.5%. All three reviewers find that fewer
  than half of the co-edited documents really needed the change.
- **Decoys judged "yes":** A 6, B 2, C 13 of 242.

**Reading.** Agreement across model families is lower than between the two Claude models, as expected
when errors are correlated within a family, but it is still substantial (kappa about 0.78). The main
finding does not depend on the reviewer's model family: the silver impact sets from commits contain
many co-edits that are not real impacts. A human check (`annotation/batch_01h/`) is still needed to
tie these numbers to people.
