# AI ground truth pilot: can this dataset evaluate DEPENDS?

10 DEV facts, 39 events, 866 candidate units, one AI judge (Claude Opus 5.6). Status: 2026-12-23.
**Every finding below is a proposal by one model. No second judge and no human has confirmed any of it.**

## Summary

- **The dataset cannot yet evaluate DEPENDS fairly.** The judge proposed 15 indirect (T2) units in 4 of 10 facts. 11 of the 15
  contain the old value literally, so plain text search can find them. Only 4 do not, in 2 facts, and 2 of those paraphrase the
  old rule closely enough that a person may call them T1.
- **DEPENDS could not be tested here.** The only available snapshot covers 66 of 419 pages, within-page only. It added 0
  candidates. For 8 of 10 facts the relevant pages were never processed, so this says nothing about whether DEPENDS works.
- **First-tier labels look about half complete.** All 25 existing labels were confirmed, and the judge proposed 27 more T1 units in 6
  facts. If confirmed, methods that find them are now being scored as wrong.
- **The original candidate pool misses direct statements.** 111 units containing an old value were in no pool. Of the 59 we
  added, the judge marked 6 as T1 and 4 as T2.
- **Do not start the 60-fact main annotation yet.** Also note that those 60 facts are the TEST split.

## Readiness

| Area | Status | Evidence | Remaining work |
|---|---|---|---|
| First-tier coverage | FAIL | 27 proposed gaps against 25 existing labels | Humans confirm the gaps; add the literal pool to the design |
| Second-tier coverage | INCONCLUSIVE | 15 proposals, 4 without the old value, 0 confirmed | Second judge, humans |
| Candidate pool fairness | PARTIAL | Equal budget of 15 per pool, random control added; graph seeds use existing labels; no DEPENDS candidates | Rerun with complete G3 and G4 edges |
| AI annotation reliability | INCONCLUSIVE | 866/866 valid, 0 of 150 random units flagged; T1/T2 line applied unevenly | Judge B and human reference |
| Human agreement | INCONCLUSIVE | No human judgments exist | A1 and A2 |
| DEPENDS evaluation readiness | FAIL | Too few text-invisible T2 units; edges incomplete | Complete edges; challenge set |
| Main annotation readiness | FAIL | Acceptance criteria cannot be computed | All of the above, and a decision on TEST exposure |

## Method

**Scope and safety.** Fact, event and split files were cross-checked; processing stops if any event is not verifiably DEV. Mixed files were
filtered to the 10 facts before anything was written or shown.

**Candidates.** The original 561 rows were kept and extended with the units changed by the superseding edit, RELATED and within-page
DEPENDS neighbours, and 15 random units per fact (807). After the first labels, a literal scan showed missing T1 units, so 59
more were added as Amendment 1 (866). Its trigger was a result, so its findings are counted separately.

**Judge.** Claude Opus 5.6, one fresh context per batch, shown only the fact, the edit and the units in random order. A transcript
audit of all 18 batches found only the batch read and the answer written, with every unit displayed. The rubric is
`llm_annotator_v1` with two clarifications, frozen before the first label (`protocol.md`).

**Second judge: missing.** The rules require a family other than Claude and Qwen (Qwen3.8 made the DEPENDS edges). No GPT or
Gemini access was available: the configured router was down and the only local model is a 1.5B router model. We did not simulate one.

## Results

| Label | Units | Facts | Contain the old value | Not in original pool | From Amendment 1 |
|---|---|---|---|---|---|
| T1 | 52 | 10 | 50 | 8 | 6 |
| T2 | 15 | 4 | 11 | 5 | 4 |
| should_review | 12 | 6 | 8 | 6 | 4 |
| not_affected | 787 | 10 | - | - | - |
| cannot_judge | 0 | 0 | - | - | - |

### First tier

- Existing labels: 25 of 25 confirmed, none disputed.
- Potential gaps: 27 units in 6 facts, 22 at confidence 5. 19 were already in the original pool, 8 were not. 8 sit on the page the
  superseding event replaces, so they do not count for that event but do count for the others.
- Clear examples: `--runtime-config` in `enable-disable-api.md`; `certificate-authority-data` in `bootstrap-tokens.md`; the kube-dns
  deprecation warning in `kubeadm-init.md`.
- **The 16 gaps reported earlier:** only one pilot fact (kube-dns, `bac3e92b…`) overlaps the finished 8.1 labels. Both of its
  8.1 gaps were also marked T1 here. The rest belong to other facts and were not opened.

### Second tier

| Question | Answer (one AI judge) |
|---|---|
| Facts with at least one T2 | 4 of 10 |
| Same page as a stating unit / other page | 8 / 7 |
| In the very section that states the fact | 6 (a section-level edge cannot help there) |
| Kinds | alias_reference 6, example_instance 5, derived_claim 2, procedure_step 2 |
| Missing from the original pool | 5 |
| Found by BM25, dense or entity search | 8 |
| Contributed only by DEPENDS | 0 (0 DEPENDS candidates existed) |

The four units without the old value are two `go get` commands that would put a repository in the wrong folder, and two
statements that a Service takes the family of the "first service cluster IP range". For the second pair the page was covered: G3 judged two
pairs linking one of the units to a stating section, both "no", and never paired the other.

**The T1/T2 line is unclear.** The judge called `fsGroup: 1000` in a manifest T2 but `certificate-authority-data: REDACTED` in sample
output T1. Both are examples using a renamed identifier. This moves units between tiers and directly changes any DEPENDS result.

### Candidate sources

Units by source; one unit can have several. This is not retrieval performance.

| Source | Candidates | T1 | T2 |
|---|---|---|---|
| BM25 | 150 | 36 | 4 |
| Dense | 150 | 36 | 7 |
| Entity | 150 | 2 | 1 |
| Local context | 99 | 4 | 4 |
| REFERENCES | 144 | 1 | 0 |
| RELATED | 150 | 10 | 3 |
| DEPENDS, within-page (partial) | 0 | 0 | 0 |
| Units changed by the edit | 20 | 19 | 1 |
| Literal match (Amendment 1) | 59 | 6 | 4 |
| Random control | 150 | 0 | 0 |

**DEPENDS coverage.** Pages with a stating section were processed for 2 of 10 facts. There, all 30 judged pairs touching a stating
section were "no". The other 8 are unknown, not negative. Cross-document edges and the later 15-page pilot edges are not in either repository.
The share of candidates missing because of this cannot be estimated.

### Agreement

AI-AI, human-human and AI-human agreement, precision, recall and the two acceptance criteria are **not available**; they
are not zero. The code for them was tested on made-up data outside the repository.

## Problems found in the existing setup

1. **Two new values for one fact.** In 6 of 10 facts `facts.jsonl` gives the conflicting event's value (for example 90 seconds) while the
   edit shown to annotators has the superseding event's (60 seconds). T1 is unaffected; T2 may change. A1 and A2 see the same mismatch in the original page.
2. **The main set is TEST.** The 60 main facts all have `split = test`. AI pre-annotation and pool tuning on them would expose test content.
3. **Pool order.** The original pools never search for the old value directly.

## Bias and circularity

- **Judge family.** Most synthetic events were written by Claude, and Judge A is Claude. Shared habits may inflate agreement with the existing labels.
- **Seeds.** Graph pools start from existing labels, which a real system would not have.
- **Edge judge.** DEPENDS edges ask nearly the same question as the T2 test. A Qwen-family annotator would make the evaluation circular.
- **Enriched pool.** 15 of 866 is not a prevalence. Nothing here estimates how common T2 is in the corpus.
- **Batching.** The judge saw all units of a fact in one context, so its labels within a fact are not fully independent.
- **Unseen units.** 52 units with an old value remain unjudged, nearly all for the generic values "Waiting" and "1.18".

## Remaining effort

| Work | Size |
|---|---|
| Judge B by chat | 18 chats, about 225,000 input tokens and 80,000 output |
| Judge B by API, one unit per call | 866 calls, roughly 1.5 million input tokens; price depends on the model chosen |
| A1 and A2 on the full pilot | 866 units each; at an assumed 30-60 seconds, 7-14 hours per person |
| Main set under the proposed review rule | about 5,200 units at the pilot's size per fact: 9% flagged (470) plus 20% of the rest (950), so about 1,400 to review, plus disagreements |

The per-unit time is an assumption; the page records real times once A1 and A2 start. Used so far: 18 agent runs, about 1.1 million
tokens written to cache, 2.0 million read from cache, 82,000 output. No external API was called.

## Answers

1. **Can AI help with T1?** Promising, not shown. It confirmed all 25 labels and its gaps quote the old value, but no human has checked it.
2. **Can AI help with T2?** Inconclusive. There is no reference, and the T1/T2 line is unstable.
3. **How much human review is needed?** For the pilot, all 866 units by two people, because this is what validates the AI. The lighter rule applies only after the criteria pass.
4. **Is the dataset suitable for evaluating DEPENDS?** Not now. Nearly all proposed indirect impacts are visible to text search or lie in the stating section.
5. **Proceed to the 60 facts?** No.
6. **Is a separate dependency-focused challenge set warranted?** Yes, provisionally. Choose facts by whether impacts exist that do
   not contain the old value, and never by whether a DEPENDS edge exists. Decide after human review.
7. **What must be done before research claims?** Human confirmation with agreement; a second judge; corrected T1 labels; complete G3 and
   G4 edges; a fixed T1/T2 rule; and one new value per fact.

## Next steps

1. Decide the T1/T2 rule for a renamed identifier inside an example, and which new value each fact uses. Do this before A1 and A2 start.
2. A1 and A2 label the pilot page. Run Judge B in parallel.
3. When G3 and G4 finish, add their candidates and judge only the new units.
4. Recompute, then decide on the main set and the challenge set.

## Limitations

Ten facts, one model, one run, temperature not controllable, and a pool amended after first results. `limit_or_number` facts, where
indirect numeric effects are most likely, are absent from the pilot.
