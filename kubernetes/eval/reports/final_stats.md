# Final statistics (v0.2)

T0 `40728c2fbabd5facf6dae3028cb9aca0ed37e211` (2021-01-01T00:00:00Z), end `1d3e64d31f7f2fa48cfef7be690bc5d0bfd7e44f`, seed 13, split time cut 2022-05-30T08:58:51Z.

## Records per file and split

| file | records | dev | test | note |
| --- | --- | --- | --- | --- |
| `clark/documents.jsonl` | 1161 |  |  | local only, not committed |
| `clark/questions.jsonl` | 3390 | 1009 | 2381 | local only, not committed |
| `k8s/documents.jsonl` | 419 |  |  |  |
| `k8s/edges.jsonl` | 21321 |  |  | rebuilt by `kmsdata parse/graph/events`, not committed |
| `k8s/events.jsonl` | 394 | 118 | 276 |  |
| `k8s/events_rotated.jsonl` | 1168 | 329 | 839 | rebuilt by `kmsdata parse/graph/events`, not committed |
| `k8s/events_single.jsonl` | 2349 | 714 | 1635 | rebuilt by `kmsdata parse/graph/events`, not committed |
| `k8s/link_masks.jsonl` | 388 | 111 | 277 |  |
| `k8s/link_masks_no_anchor.jsonl` | 388 | 111 | 277 |  |
| `k8s/mislabel_variants/rate_10.jsonl` | 927 |  |  |  |
| `k8s/mislabel_variants/rate_25.jsonl` | 927 |  |  |  |
| `k8s/mislabel_variants/rate_50.jsonl` | 927 |  |  |  |
| `k8s/renames.jsonl` | 710 |  |  |  |
| `k8s/replay/checkpoints.jsonl` | 54 |  |  |  |
| `k8s/replay/sequence.jsonl` | 2647 |  |  |  |
| `k8s/synthetic_events.jsonl` | 533 | 145 | 388 |  |
| `k8s/units.jsonl` | 19433 |  |  | rebuilt by `kmsdata parse/graph/events`, not committed |
| `text2kgbench/sample.jsonl` | 500 | 145 | 355 |  |
| `wikicontradict/pairs.jsonl` | 253 | 63 | 190 |  |

## Labels

| git event quality | events |
| --- | --- |
| gold | 39 |
| rejected | 77 |
| silver | 278 |

| git event llm_quality | events |
| --- | --- |
| gold | 55 |
| not reviewed | 244 |
| rejected | 55 |
| silver | 40 |

Main set (contested events excluded):

| synthetic label | events | human_verified |
| --- | --- | --- |
| additive | 116 | 16 |
| superseding | 219 | 30 |
| conflicting | 102 | 16 |

### Synthetic label × declared document type

If a label sits in only one column, the document type alone gives it away (review finding, v0.2).

| label | new_knowledge | existing_knowledge_update |
| --- | --- | --- |
| additive | 116 | 0 |
| superseding | 122 | 97 |
| conflicting | 102 | 0 |

Type-only baseline (predict the majority label for each declared type, read no content): accuracy 0.501; superseding recall 1.000, precision 0.501.

Contested (kept in `synthetic_events.jsonl` with `contested: true`, left out of the main set and `experiment_set/`): conflicting × existing_knowledge_update: 96. Two human reviewers read most cross-type conflicting edits as the page owner's update; both accepted the label for 3 of 16 (batch_04, `reports/synthetic_human_check_batch_04.json`).

## Software

Python 3.11.14; pydantic 2.14.4, pyyaml 6.0.4, typer 0.29.3, markdown-it-py 4.3.0, tiktoken 0.14.0, huggingface-hub 2.5.0, requests 2.34.2, matplotlib 3.11.2. Exact pins are in `uv.lock`. Tokenizer for token counts: tiktoken `o200k_base`.

