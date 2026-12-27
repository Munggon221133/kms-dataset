# Same-page round, AI judges only (DEV and TEST)

Two AI judges label every leaf unit, not judged before, of each page that holds a unit both judges of an earlier round
called T1. The earlier pools reach a T2 unit mostly when BM25 or the dense model already finds it; this pool does not
depend on retrieval, so "T2 on the same page as T1" is labelled completely for the facts that have labels.

The labels are provisional: agreement of two models, no person has checked them. Batches 033 to 263 are TEST data:
do not use them to choose any setting.

## Size

| Split | Source of the T1 pages | Facts | Units | Batches |
|---|---|---|---|---|
| dev | `ai_pilot_v2`, primary scenarios | 9 | 1,137 | 001 to 032 |
| test | `ai_main_v1` | 56 | 8,203 | 033 to 263 |

One pool, `P13_same_page`. No random controls: every unit is from a T1 page. Rubric, batch format, limits per batch,
Judge B instruction and answer schema are the pilot's, byte for byte. `internal/manifest.json` has the hashes.

## Run

From the `kms-dataset` root:

```
python kubernetes/eval/rq1_second_tier/ai_samepage_v1/tools/samepage.py check
python kubernetes/eval/rq1_second_tier/ai_samepage_v1/tools/judge_b.py --preflight
python kubernetes/eval/rq1_second_tier/ai_samepage_v1/tools/judge_b.py --resume
python kubernetes/eval/rq1_second_tier/ai_samepage_v1/tools/samepage.py import --judge judge_b --model gpt-6-luna
python kubernetes/eval/rq1_second_tier/ai_samepage_v1/tools/samepage.py analyze
python kubernetes/eval/rq1_second_tier/ai_samepage_v1/tools/samepage.py consensus
```

Judge B needs the Codex CLI. Set `CODEX_EXE` to the binary when it is not at the runner's default (Windows) path.
`judge_b.py --status` prints "of 1479 judgments": that total is the pilot's and is wrong here; the batch count is right.

## Status (2026-12-24)

| Judge | State |
|---|---|
| Judge A `claude-opus-5-6` | Complete: 263 of 263 batches, 9,340 valid answers, 0 invalid lines, 0 retries. One fresh context per batch; each read only its own batch and wrote its own answer. DEV: 1,136 `not_affected`, 1 `should_review`. TEST: 8,091 `not_affected`, 50 `should_review`, 38 `must_update` T2, 4 `must_update` T1, 20 `cannot_judge`. About 13.5 million tokens. Its labels alone are one model's opinion |
| Judge B `gpt-6-luna` | Partial: 181 of 263 batches, 6,432 of 9,340 answers. Batches 146 and 154 have no accepted answer after 3 attempts each; 184 to 263 have not run. The model differs from the pilot and `ai_main_v1` (`gpt-6.3-astra`); effort, instruction and isolation are the same |

## Limits

- Only pages with a T1 unit both judges agreed on. A page whose T1 unit is a disagreement is not covered.
- A judge reads long runs of unaffected units from one page; no control measures whether that lowers its attention.
- Judge A is from the same model family as the writer of most synthetic events.
