# Annotation protocol, AI pilot v1 (frozen before inference)

Scope: the 10 DEV facts with `phase = pilot` in `../facts.jsonl`. The other 60 facts are TEST and are never written
to this folder, shown to a judge or analysed. Base rubric: `../prompts/llm_annotator_v1.md`, semantics unchanged.

## Labels

| Label | Tier | Meaning |
|---|---|---|
| must_update | T1 | The unit states the changed fact (old value or a recognisable paraphrase) and becomes wrong. |
| must_update | T2 | The unit does not state the fact but becomes false, unusable or fails its purpose because it depends on it. |
| should_review | - | Still correct, but its scope, recommendation or example may now mislead. Never merged into must_update. |
| not_affected | - | The change does not invalidate the unit. |
| cannot_judge | - | Not enough evidence or context. |

T2 needs the substitution test: accept the new value, keep every unrelated fact, and name the sentence, example or step
that fails, in one inference step from the fact. If the unit fails only through another affected unit, it is
should_review. Shared topic, links, similarity and graph edges are not evidence. Kinds: derived_claim,
example_instance, procedure_step, precondition, quantitative, alias_reference. There is no quota: zero T2 is a valid result.

## Pilot clarifications (prompt version `llm_annotator_v1+pc1`)

1. **New value.** In 6 of 10 facts the `New value` in `facts.jsonl` is that of the *conflicting* event, while the diff
   shown is the *superseding* event's and has another value. Judges use the `New value` line. Either way the old value
   no longer holds, so T1 is the same; T2 may differ and must be rechecked per event (see below).
2. **Evidence.** `evidence_span` is one contiguous exact copy from the unit, for must_update and should_review.
3. **No truncation.** Units are shown in full (the base tool cuts at 4,000 characters, which affects 2 units), with
   up to 600 characters of neighbouring context on each side.
4. **Batches.** One batch per fact, one fresh context per batch, as in `tools/chat_batches.py`.

## Blinding

Judges and human reviewers see only the fact, the diff, and each unit with its page, section, type and neighbours, in seeded random
order. They never see pools, ranks, scores, edges, existing labels, other judges' answers or results. An LLM judge may
open its own batch file only; its tool calls are checked afterwards.

## Fact level to event level

Labels are per fact. The mapping follows `../tools/build_gold.py`; nothing is propagated automatically:

- **additive**: the old value still holds, so must_update and should_review are empty. Any flag is a false alarm.
- **superseding**: fact-level labels apply, except to units of the page the event itself replaces.
- **conflicting**: the same units are touched, but as "resolve the conflict", not "apply the new value".
- **Events whose new value differs from the judged one**: T1 carries over; T2 and should_review are provisional
  until a person rechecks them against that event's value.

## Status of labels

`llm_single` (one judge), `llm_consensus` (two judges of different families agree), `llm_disagreement`. `human_verified`
and `adjudicated` are only for real human work. Two runs or personas of one model never count as two judges. AI labels
are never written to `gold.jsonl`. A valid answer is never regenerated because of its label; only missing or
malformed answers are retried.

## Acceptance criteria

Those of the repository (kappa with each person within 0.1 of person-person kappa; at least 90% of human must_update
flagged), plus T2 recall on its own. Fewer than 10 human-confirmed T2 units means T2 reliability is **inconclusive**.

## Amendment 1 (after the first 807 Judge A labels, candidates only)

A literal scan showed 111 units that contain an old value but were in no pool, so missing T1 units could not be seen.
Pool `P11_literal` adds them, at most 15 per fact, ranked by BM25 on the statement. Rubric, prompt and the 807 existing
labels are unchanged. The amendment was triggered by T1 coverage, so findings from it are reported separately.
