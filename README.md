# kms-dataset

Evaluation data for the Agentic KMS research project, built from the English Kubernetes
documentation (CC BY 4.0) plus three supporting public datasets. What the data is, how it was made
and its limitations: [DATASET_CARD.md](DATASET_CARD.md). Licences and attribution:
[DATA_LICENSES.md](DATA_LICENSES.md).

## Install

Needs Python 3.11+, Git and [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
```

## Repository layout

```
kms-dataset/
├── README.md, DATASET_CARD.md, DATA_LICENSES.md   start here
├── pyproject.toml, uv.lock     Python dependencies
├── config/                     default.yaml (all settings, seed 13); sources.lock.json (source pins)
├── src/kmsdata/                code; Typer CLI `kmsdata`
├── tests/                      pytest
├── prompts/                    prompts given to the LLM sub-agents and Codex (kept as a record)
│
├── data/
│   ├── raw/                    downloaded sources (not in Git; `kmsdata acquire`)
│   ├── interim/                scratch (not in Git; recreated by `build-all`)
│   ├── llm_outputs/            LLM, agent and Codex outputs; cannot be regenerated
│   │   ├── 7.2_fact_confirm/   input chunks and Sonnet answers (out/)
│   │   ├── 7.3_triggers/       one folder per fact: brief, additive, superseding, conflicting
│   │   └── 7.4_blind_check/    items/, key/ (answer key), out/ (Codex answers)
│   └── processed/              final dataset
│       ├── MANIFEST.json       sha256 of every file
│       ├── k8s/                corpus, events, synthetic events, masks, splits, replay, mislabel variants
│       └── wikicontradict/, text2kgbench/, clark/   external sets (CLARK local only)
│
├── annotation/                 human and LLM review work
│   ├── batch_01/, batch_01_key/      30 events, LLM reviewers A/B/C
│   ├── batch_01h/, batch_01h_key/    the same events, reviewer H1
│   └── batch_02/                     48 items, reviewer H2 (review.html)
│
├── reports/                    statistics and notes per phase, figs/ (mostly written by `build-all`)
│
└── experiment_set/             the dataset as plain markdown folders
    ├── README.md
    ├── existing_knowledge_base/      419 pages: the knowledge base at T0
    └── incoming_documents/           709 events, each with document.md, README.md, expected.json
        ├── new_knowledge/{git,synthetic}/              66 + 218
        └── existing_knowledge_update/{git,synthetic}/  328 + 97
```

| Part | In Git | Can be rebuilt |
| --- | --- | --- |
| `data/raw/` | no | yes, `kmsdata acquire` |
| `data/interim/` | no | yes, `build-all` |
| `data/processed/`, `reports/`, `experiment_set/` | yes (large files excepted, see below) | yes, `build-all`, byte-identical |
| `data/llm_outputs/`, `annotation/` | yes | no: LLM and human work |

To run experiments against a knowledge-base system, `experiment_set/` is enough. The code and
`data/processed/` are for checking or rebuilding the data.

## Rebuild everything

```powershell
uv run kmsdata acquire      # download sources into data/raw/ (network; pins in config/sources.lock.json)
uv run kmsdata build-all    # all phases that need neither a person nor an LLM (~10 min)
uv run kmsdata validate     # schemas + cross-file consistency rules
uv run pytest               # tests
```

`build-all` makes no LLM calls and asks no reviewers. The LLM, Codex and human answers it needs are stored
in the repository (`data/llm_outputs/`, `annotation/`), and the steps that used them are rebuilt from
those files. `data/interim/` is local scratch that `build-all` recreates; it is not tracked. Running it
twice gives byte-identical files; checksums are in `data/processed/MANIFEST.json`.

Single phases: `explore`, `parse`, `graph`, `events`, `facts`, `mislabel`, `external`, `splits`.
To get the corpus graph at any commit, for example a replay checkpoint:

```powershell
uv run kmsdata materialize --sha <commit-sha>
```

Commands that are **not** part of `build-all`, because they need people or LLMs or would overwrite
stored work: `annotate-build`, `annotate-import`, `annotate-human-check`, `annotate-compare`,
`review-page`, `import-batch02`. One-off generators that would overwrite stored work refuse to run
unless given `--force`.

## Experiment set as plain folders

`experiment_set/` holds the same data as markdown files, ready to feed to a knowledge-base system:
`existing_knowledge_base/` (419 pages at T0) and `incoming_documents/{new_knowledge,existing_knowledge_update}/{synthetic,git}/<event_id>/`,
each with `document.md`, a `README.md` stating the expected result after upload, and `expected.json`.
Start with [experiment_set/README.md](experiment_set/README.md). Rebuild with `uv run kmsdata export-experiment`
(also run by `build-all`).

## Files

All data files are JSONL (one record per line, UTF-8, LF).

| File | What |
| --- | --- |
| `data/processed/k8s/documents.jsonl`, `units.jsonl`, `edges.jsonl` | corpus at T0: pages, units (document/section/block), rule-based edges |
| `data/processed/k8s/link_masks.jsonl`, `link_masks_no_anchor.jsonl` | RQ1 hidden links |
| `data/processed/k8s/events.jsonl` | RQ2 multi-file change events (`events_single`, `events_rotated` also built) |
| `data/processed/k8s/synthetic_events.jsonl` | RQ3 additive / superseding / conflicting events |
| `data/processed/k8s/replay/` | RQ4 sequence and checkpoints |
| `data/processed/k8s/mislabel_variants/rate_{10,25,50}.jsonl` | RQ6 declared-type flips |
| `data/processed/k8s/splits.json` | dev/test ids for every dataset |
| `data/processed/{wikicontradict,text2kgbench,clark}/` | external sets (CLARK is built locally, never committed) |

`units.jsonl`, `edges.jsonl`, `events_single.jsonl` and `events_rotated.jsonl` are not in Git because of
their size. `kmsdata build-all` (or `parse`, `graph`, `events`) recreates them.

## Loading the data in experiment code

```python
import json
from pathlib import Path

K8S = Path("data/processed/k8s")

def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]

splits = json.loads((K8S / "splits.json").read_text(encoding="utf-8"))
test_ids = set(splits["k8s_events"]["test"])

events = [e for e in read_jsonl(K8S / "events.jsonl") if e["event_id"] in test_ids]
# Impact labels from people where they exist, otherwise from the LLM reviewers:
reviewed = [e for e in events if e["gold_impact"]["quality"] != "silver" or "llm_quality" in e["gold_impact"]]

synthetic = [e for e in read_jsonl(K8S / "synthetic_events.jsonl")
             if e["event_id"] in set(splits["k8s_synthetic_events"]["test"])]
noisy = {r["event_id"]: r["declared_type_noisy"] for r in read_jsonl(K8S / "mislabel_variants" / "rate_25.jsonl")}
```

An event's `parent_sha` is the corpus state the event applies to. Build that state with
`kmsdata materialize --sha <parent_sha>`. Only events marked `unchanged_since_t0` can be scored on the
T0 graph directly.
