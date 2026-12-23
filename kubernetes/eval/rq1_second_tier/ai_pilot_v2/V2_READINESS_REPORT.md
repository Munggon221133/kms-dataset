# V2 readiness

2026-12-23. DEV only. This report holds no finding of either judge, so annotators' coordinators can read it.

## Status

| Area | Status | Evidence |
|---|---|---|
| Rules, scenarios, candidates | FROZEN | `PREFLIGHT_REPORT.md`, `internal/manifest.json` |
| Judge A | COMPLETE | 47 of 47 batches, 1,479 valid, 0 missing, 0 retries |
| Judge B | COMPLETE | 47 of 47 batches, 1,479 valid, 0 missing; 1 failed attempt (network) repeated |
| A1 and A2 | READY, not started; deferred until after the first results presentation (2026-12-24), agreed with the research advisor | 10 primary scenarios, 941 units each; the full save, import and resume cycle is tested |
| Import, agreement, adjudication | READY | Tested on fabricated answers |
| Judge A / Judge B agreement | DONE, private | `internal/private_agreement/`; not for A1, A2 or adjudicators |
| Judges against people | READY, not run | `tools/agreement.py human`; refuses until A1 and A2 are complete |
| DEPENDS round | NOT RUN; the 15-page pilot edge files are now found, with matching hashes | `DEPENDS_GRAPH_ARTIFACTS.md` |
| Fact export bug | FIX PROPOSED, not applied | `proposed_exporter/` |

## Judge A execution

- Model recorded in every transcript: `claude-opus-5-6`. One fresh context per batch, 47 runs, inside the existing session; no paid external API was called.
- Each run made two calls that touch files: one read of its own batch and one write of its own answer. Every run saw all its units.
- Raw answers were saved before parsing (`answers/judge_a/`), and their hashes are in `internal/judgments/judge_a_execution.json`.
- About 186,000 output, 2.06 million cache-write and 5.47 million cache-read tokens.
- To resume an interrupted pass: run the import; it lists the batches and units without a valid answer and keeps every valid one.

## Judge B execution

- Model requested for every batch: `gpt-6.3-astra`, reasoning effort high, through Codex CLI 0.180.0 with a ChatGPT Plus login. Codex does not report which model
  answered. It replaces the planned GPT-5.5 Thinking.
- One fresh process per batch with no usable tools; it received only the frozen instruction and the batch. The isolation test is part of
  `tools/run_codex_judge_b.py --preflight`. No tool use appears in any run.
- 48 attempts for 47 batches. The first attempt of batch 021 got no reply because the network was down. No valid answer was regenerated. After that failure the
  time limit per attempt was cut from 40 to 10 minutes; model, effort, instruction and batches did not change.
- 431,735 input and 95,283 output tokens, of which only 4,689 were reasoning tokens.
- Configuration, hashes, raw replies and logs: `internal/judge_b_codex/`.

## Human validation

Only the 10 primary scenarios get human labels. The 6 secondary scenarios (538 units) stay AI-only and are never called human-validated. Whether to extend is decided
after the primary agreement is known. Expect 8-16 hours per person at 30-60 seconds per unit.

## DEPENDS coverage

| | Within-page | Cross-document |
|---|---|---|
| Snapshot of 21 December | 67 of 419 pages started, 66 complete; 271 edges | none |
| Pages that state a pilot fact | 2 of 22 | none |
| Candidates it adds to V2 | 0 | 0 |

Missing coverage is not evidence against DEPENDS.

## Limits

- Ten facts, chosen by type, with no `limit_or_number` fact.
- Secondary scenarios reuse the same units, so they are not independent evidence. Intervals resample facts.
- Existing labels were used to build some candidate pools, as in V1.
- The generic values add many units that are probably unrelated. Read kappa and positive agreement, not raw agreement.
- Judge A shares its model family with the writer of most synthetic events. An OpenAI model wrote the superseding new pages, so Judge B is not fully independent of them.
- Nobody who has seen either judge's results should annotate or adjudicate before their own labels are final.

## Order of work

1. A1 and A2 work independently, in any order. 2. Import; agreement before adjudication. 3. Adjudicate every disagreement and every mixed-role unit.
4. Add the DEPENDS round when the edge files exist. 5. Decide on the secondary scenarios, then on the main set.
