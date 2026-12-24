# Test-set expansion rounds, AI judges only (TEST)

Three rounds that add labels to the TEST split so that "T2 on the same page as T1" has at least 50 events and 100
sections. All data here is TEST: do not use it to choose any setting. Labels are provisional: agreement of models,
no person has checked them. Until Judge B has run, every label of these rounds is one model's opinion.

| Round | What is judged | Scenarios | Units | Batches |
|---|---|---|---|---|
| `ai_conflict_v1` | Conflicting events of the 60 `ai_main_v1` facts that give another value than the judged one | 37 | 876 | 39 |
| `ai_test_ext_v1` | The 29 test facts not in `ai_main_v1`, superseding value. Pools of `ai_main_v1` plus `P13_same_page` (every leaf unit of a page with an old-gold `must_flag` unit) | 29 | 6,488 | 176 |
| `ai_test_ext_conflict_v1` | Conflicting events of those 29 facts that give another value | 16 | 380 | 16 |

A conflicting-value round judges, per scenario, every unit that was not `not_affected` under the judged value
(`P14_prior_flag`) and 15 units that were (`P15_prior_negative`, the controls). Other units count as not affected.
Conflicting events that give the judged value reuse its labels: `internal/reuse_events.jsonl` (11 and 8 events).
One test fact (`344107629c7ed196`) has only an additive event and is in no round.
Rubric, batch format, Judge B instruction and answer schema are the pilot's, byte for byte (`internal/manifest.json`).

## Run

From the `kms-dataset` root. Tools: `ai_conflict_v1/tools/conflict.py`, `ai_test_ext_v1/tools/ext.py`,
`ai_test_ext_conflict_v1/tools/extconflict.py`; each has `check`, `import`, `analyze`, `consensus`
(the two conflicting rounds also `controls`). Judge B for all three:

```
python kubernetes/eval/rq1_second_tier/ai_conflict_v1/tools/judge_b.py <round> --preflight
python kubernetes/eval/rq1_second_tier/ai_conflict_v1/tools/judge_b.py <round> --resume
python <the round's tool> import --judge judge_b --model gpt-6.3-astra
python <the round's tool> analyze
python <the round's tool> consensus
```

`judge_b.py --status` prints "of 1479 judgments": that total is the pilot's; the batch count is right.
`ai_test_ext_v1/tools/gold.py merge` joins all TEST rounds into the form `second_tier_gold.py build` reads
(`--judges both` uses a round only when its consensus exists); `gold.py count` counts events with a same-page T2.

## Status (2026-12-24)

| Round | Judge A `claude-opus-5-6` | Judge B `gpt-6.3-astra` |
|---|---|---|
| `ai_conflict_v1` | 876 of 876 valid, 0 invalid lines. Flagged: 211 `must_update`, 99 `not_affected`, 11 `should_review`. Controls `must_update`: 2 of 555 | Not started |
| `ai_test_ext_v1` | 6,488 of 6,488 valid, 0 invalid lines. 99 `must_update` T1, 146 T2, 20 `should_review`, 6,223 `not_affected` | Not started |
| `ai_test_ext_conflict_v1` | 380 of 380 valid, 0 invalid lines. Flagged: 130 `must_update`, 7 `not_affected`, 3 `should_review`. Controls `must_update`: 0 of 240 | Not started |

With Judge A alone for the new rounds: 73 TEST events with a same-page T2, 161 sections summed over events
(83 distinct), 33 facts.

## Limits

- Conflicting rounds judge only earlier flagged units and 15 controls per scenario, not every unit.
- `ai_test_ext_conflict_v1` takes its flagged units and controls from Judge A of `ai_test_ext_v1` alone.
- Judge A is from the same model family as the writer of most synthetic events.
- Events of one fact share most of their gold; the unit of analysis stays the fact.
