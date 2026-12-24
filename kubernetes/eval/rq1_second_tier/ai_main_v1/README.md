# Main set, AI judges only (TEST split)

Round A of the second-tier test set: two AI judges label candidate units for the 60 `main` facts, all from the TEST split.
The labels are provisional. They show where two models agree, not what is correct, and no person has checked them.

**Do not use these labels to choose any setting.** They are TEST data. Settings are chosen on DEV (`ai_pilot_v2/`).

## What is here

| Path | Content |
|---|---|
| `packages/judge_a/batches/` | 153 batch files for Judge A (`claude-opus-5-6`) |
| `judge_b_blind_export/` | The same 153 files for Judge B (`gpt-6.3-astra` through Codex CLI), byte for byte |
| `answers/judge_a/`, `answers/judge_b/` | Raw answers, one JSON Lines file per batch |
| `internal/` | Facts, candidates with their pools, manifest with hashes. Judges never see this folder |
| `tools/main.py` | `build`, `check`, `import`, `analyze` |
| `tools/judge_b.py` | The pilot's Codex runner, pointed at this folder |

Size: 60 facts, 4,923 units, 56 to 112 per fact.

## Same as the pilot (`ai_pilot_v2`)

Rubric (`llm_annotator_v2.md`, copied unchanged), batch format, limits per batch, Judge B instruction and answer schema, unit order shuffled per fact,
no pool name in any file a judge reads.

## Different from the pilot

| Difference | Reason |
|---|---|
| One scenario per fact: the superseding value | Keeps the round at 4,923 units. A conflicting event that gives another value is not judged |
| Fact `77c31d3527fe1492` uses its conflicting event | It has no superseding event |
| 7 facts: the new value is not word for word in the evidence | The incoming page paraphrases it. `value_literal_in_evidence` in `internal/facts.jsonl` marks them |
| No lexical pool (P12) and no alias patterns | The pilot's patterns were written by hand per fact. `lexical` here means only that the unit contains the old value word for word |
| No pages for human annotators | This round has no human annotators |

## Pools

| Pool | Units | Source |
|---|---|---|
| P0 old gold, P1 BM25, P2 dense, P3 entity, P4 local context, P6 graph | 196, 900, 885, 899, 480, 890 | `../candidates.jsonl`, unchanged |
| P7 changed units | 98 | Units of the replaced page whose lines the incoming page drops |
| P8 RELATED | 893 | `exp-impact-01` RELATED edges, `top_k:5`, from the sections that state the fact |
| P11 literal | 290 | Units that contain the old value word for word, top 15 per fact by BM25 |
| P10 random | 900 | 15 per fact, in no other pool. They estimate how much the pools miss |

A unit can be in several pools.

## Limits

- **Literal coverage is partial for 20 facts.** 7,529 units contain an old value and are in no pool. Almost all belong to short values such as `1`, `0`
  and `default`. `internal/literal_coverage.jsonl` has the count per fact.
- No DEPENDS pool. It is added as a later round when the full G3/G4 graph exists.
- T2 labels are complete only inside the pools.
- Judge A is from the same model family as the writer of most synthetic events.

## Run

From the `kms-dataset` root:

```
python kubernetes/eval/rq1_second_tier/ai_main_v1/tools/main.py check
python kubernetes/eval/rq1_second_tier/ai_main_v1/tools/judge_b.py --preflight
python kubernetes/eval/rq1_second_tier/ai_main_v1/tools/judge_b.py --resume
python kubernetes/eval/rq1_second_tier/ai_main_v1/tools/main.py import --judge judge_b --model gpt-6.3-astra
```

`judge_b.py --status` prints "of 1479 judgments". That total is the pilot's and is wrong here; the batch count is right.

## Status (2026-12-23)

| Judge | State |
|---|---|
| Judge A `claude-opus-5-6` | Complete: 153 of 153 batches, 4,923 valid answers, 0 invalid lines, 0 retries. One fresh context per batch; each read its own batch and wrote its own answer |
| Judge B `gpt-6.3-astra` | Complete: 153 of 153 batches, 4,923 valid answers. Codex version, model, effort, instruction and arguments are identical to the pilot's frozen configuration |

Judge A used about 55,000 tokens per batch, about 8.5 million in total. Its labels alone are one model's opinion.

## Agreement (private: not for future human annotators)

`main.py analyze` writes `internal/analysis/`. Both judges, 4,923 units: raw agreement 0.971, kappa on must-update 0.947 (95% interval 0.919 to 0.971).
144 units disagree and are left out of the labels. Of the 900 random controls, 899 are `not_affected` for both judges and one is `should_review` for Judge B.

Units both judges agree on, lifted to sections (a section is T1 if it holds an agreed T1 unit, T2 if it holds an agreed T2 unit and no T1 unit):

| | Sections | Facts with at least one |
|---|---|---|
| T1 | 197 | 59 of 60 |
| T2 | 111 | 27 of 60 |
| T2 where no agreed unit contains the old value | 6 | 4 |

These counts include sections of the page an event replaces, which a ranking run leaves out.

## Impact runs on these labels (private, TEST)

`internal/private_agreement/impact_eval/`: gold files and three runs of `run_impact.py --split test` (`t1`, `t2`, `t1_t2`) with the method grid of the dev
ablation run, unchanged. Each folder has `summary.json`, `rows.jsonl` and `table.md` (means per fact).

- Gold: 166 T1 sections in 56 facts, 112 T2 sections in 27 facts, 106 events. Units with mixed roles (36), disagreements (140) and units both judges
  call `should_review` or `cannot_judge` (40) are unknown: their sections leave the ranking.
- recall@10, diff query: RRF 0.736 (T1) and 0.512 (T2); RRF + REFERENCES + RELATED with 5 seeds 0.737 and 0.526. Neither difference is significant.
- No DEPENDS edges. About half of each method's top 10 was never judged and counts as wrong.
- The runs record `code_commit f7044d4+dirty`: they were made with the `second_tier_gold.py` change that was committed right after them.
