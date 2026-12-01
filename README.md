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
│   ├── batch_01/, batch_01_key/      150 events, LLM reviewers A/B/C
│   ├── batch_01h/, batch_01h_key/    30 of those events, reviewer H1
│   ├── batch_01h2/                   the same 30 events, second reviewer H3 (imported into batch_01h)
│   ├── batch_02/                     48 synthetic items, reviewer H2 (review.html)
│   ├── batch_03/, batch_03_key/      100 new events, reviewer H4
│   └── batch_04/                     32 cross-type synthetic items, reviewers H5 and H6
│
├── reports/                    statistics and notes per phase, figs/ (mostly written by `build-all`)
│
├── experiment_set/             events that run on the T0 knowledge base, as plain markdown folders
│   ├── README.md
│   ├── existing_knowledge_base/      419 pages: the knowledge base at T0
│   └── incoming_documents/           445 events, each with document.md, README.md, expected.json
│       ├── new_knowledge/{git,synthetic}/              4 + 340
│       └── existing_knowledge_update/{git,synthetic}/  6 + 95
│
└── experiment_set_replay/      384 Git events that need the knowledge base at their own base commit
                               (`kmsdata materialize --sha <base_kb>`); never run them on T0
```

| Part | In Git | Can be rebuilt |
| --- | --- | --- |
| `data/raw/` | no | yes, `kmsdata acquire` |
| `data/interim/` | no | yes, `build-all` |
| `data/processed/`, `reports/`, `experiment_set/`, `experiment_set_replay/` | yes (large files excepted, see below) | yes, `build-all`, byte-identical |
| `data/llm_outputs/`, `annotation/` | yes | no: LLM and human work |

To run experiments on the T0 knowledge base, `experiment_set/` is enough. Git events in
`experiment_set_replay/` also need `data/raw/` and `kmsdata materialize`. The code and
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
stored work: `annotate-build`, `annotate-import`, `annotate-human-check`, `annotate-second-reviewer`,
`annotate-compare`, `review-page`, `import-batch02`, `synth-human-check`, `crosstype-export`, `check-export`. One-off generators
that would overwrite stored work refuse to run unless given `--force`.

## v0.2 review fixes: how they were made

- **More RQ2 review: done.** `annotation/batch_03/` (100 new events, H4) and `annotation/batch_01h2/` (second
  reviewer H3 on the batch_01h events) are imported. Re-import with the commands in each folder's README.
- **Cross-type RQ3 events** (conflicting edits of existing pages, superseding new pages), so that the
  declared document type no longer gives away the label:
  1. `uv run kmsdata crosstype-export` writes one work folder per fact to `data/llm_outputs/7.3x_triggers/`,
     each with `brief.md` (prompt `prompts/trigger_generate_crosstype_v1.md`).
  2. A model from a family other than Claude (e.g. Codex) carries out each brief and writes the exact
     model version into `meta.json`. `uv run kmsdata crosstype-status` checks the content of every document
     (values match the brief, the edit is minimal and adds no recency words or versions, the new page has its
     own title, the right value and version, 400–900 words, and no sentences shared with other pages).
     A document is used only if it passes.
  2b. `uv run kmsdata crosstype-redo` archives the round in `data/llm_outputs/7.3x_rejected/round_NN/`, keeps
     the documents that pass, and writes new briefs (prompt `trigger_generate_crosstype_v2`) for the rest.
     Round 1 (2026-11-30): every new page was the same template text and 96 used the wrong value, so all 124
     were redone; 102 of 124 edits were kept.
  3. `uv run kmsdata check-export --variant cross_type` writes label-hidden items to
     `data/llm_outputs/7.4x_blind_check/`. A Claude model answers them into `out/chunk_NN.csv`; set
     `llm.crosstype_checker_label` in the config to its exact version.
  4. `uv run kmsdata build-all` keeps the cross-type events whose blind label matches.
  5. `uv run kmsdata synth-human-check --variant cross_type` samples about 15% of them, equally per label, into
     `annotation/batch_04/` for a human label check. `build-all` imports every `answers_*.csv` there.

  Outcome (2026-12-01): round 2 passed 123 edits and 124 new pages; the blind check (Claude Sonnet 5.5) kept
  96 conflicting edits and 122 superseding pages. In `batch_04` two reviewers (H5, H6) both accepted 14 of 16
  superseding labels but only 3 of 16 conflicting ones: an unannounced value change in an existing page reads
  as an update. The conflicting edits are kept with `contested: true` and left out of the main set and
  `experiment_set/`. See "Known limitations" in `DATASET_CARD.md`.

## Experiment set as plain folders

`experiment_set/` holds every event that can be tested on the T0 knowledge base, as markdown files ready to
feed to a knowledge-base system: `existing_knowledge_base/` (419 pages at T0) and
`incoming_documents/{new_knowledge,existing_knowledge_update}/{synthetic,git}/<event_id>/`, each with
`document.md`, a `README.md` stating the expected result after upload, and `expected.json`.
Git events that need a later corpus state are in `experiment_set_replay/<type>/<event_id>/`; run each on
`kmsdata materialize --sha <base_kb>`, never on T0. `kmsdata validate` fails if an event in
`experiment_set/` needs a page missing from its T0 knowledge base.
Start with [experiment_set/README.md](experiment_set/README.md) and
[experiment_set_replay/README.md](experiment_set_replay/README.md). Rebuild with `uv run kmsdata export-experiment`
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

## Scoring RQ2

Write one line per Git event, `{"event_id": ..., "flagged_documents": [...]}` (doc ids or
`existing_knowledge_base/...` paths), then:

```powershell
uv run kmsdata rq2-score predictions.jsonl --split test --out rq2_test.json
```

It prints recall, precision, F1 and false-alarm rate with a 95% percentile bootstrap CI over events, for
`reviewed` (human or LLM labels: the main result), `human`, `llm_only` and `silver` (unreviewed, a noisy
upper bound). Precision counts only documents that have a label. An event with no prediction line counts
as flagging nothing.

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
# Impact labels from people where they exist, otherwise from the LLM reviewers. Report main RQ2 results on
# these only (with a bootstrap CI); unreviewed silver events are a noisy upper bound.
reviewed = [e for e in events if e["gold_impact"]["quality"] != "silver" or "llm_quality" in e["gold_impact"]]

# contested events (cross-type conflicting edits) are not gold for any label; leave them out of RQ3 scores
synthetic = [e for e in read_jsonl(K8S / "synthetic_events.jsonl")
             if e["event_id"] in set(splits["k8s_synthetic_events"]["test"]) and not e.get("contested")]
noisy = {r["event_id"]: r["declared_type_noisy"] for r in read_jsonl(K8S / "mislabel_variants" / "rate_25.jsonl")}
```

An event's `parent_sha` is the corpus state the event applies to. Build that state with
`kmsdata materialize --sha <parent_sha>`. Only events marked `unchanged_since_t0` (10 of 394) can be scored
on the T0 graph directly.
