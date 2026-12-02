# kms-dataset

Data for the Agentic KMS research project: raw markdown knowledge bases and the evaluation data built on them.
The main dataset is the English Kubernetes documentation at T0 (2021-01-01, CC BY 4.0), plus two supporting
public sets. What the data is, how it was made and its limitations: [DATASET_CARD.md](DATASET_CARD.md).
Licences and attribution: [DATA_LICENSES.md](DATA_LICENSES.md).

**This repository holds files only, no code.** Processing (parsing, sections, links, graph, LLM steps) lives in
[agentic-knowledge-management](https://github.com/munggonkbtg/agentic-knowledge-management), which reads a dataset
folder from here. The code that built v0.2 (`kmsdata`) is kept at tag `v0.2` and branch `legacy/kmsdata`.

## Layout

```
kms-dataset/
├── README.md, DATASET_CARD.md, DATA_LICENSES.md   start here
├── MANIFEST.json              sha256 of every file under datasets/ and eval/
├── sources.lock.json          pinned source versions (Kubernetes website, external sets)
│
├── datasets/                  raw markdown knowledge bases, one folder each
│   └── k8s-t0/
│       ├── dataset.yaml       name, licence, source commit, dialect (hugo), id prefix, scope rules
│       ├── docs/              419 pages = content/en/docs/ at T0, byte-identical
│       └── _site/i18n/en.toml site file the Hugo dialect needs (i18n strings at T0)
│
└── eval/                      evaluation data (labels, events, masks); never fed to the graph builder
    ├── k8s-t0/
    │   ├── README.md          how to run one incoming document against the T0 knowledge base
    │   ├── incoming_documents/  445 events: document.md, README.md, expected.json each
    │   │   ├── new_knowledge/{git,synthetic}/              4 + 340
    │   │   └── existing_knowledge_update/{git,synthetic}/  6 + 95
    │   ├── rq1/               link_masks.jsonl, link_masks_no_anchor.jsonl (hidden links)
    │   ├── rq2/               events.jsonl (multi-file change events), renames.jsonl
    │   ├── rq3/               synthetic_events.jsonl (additive / superseding / conflicting)
    │   ├── rq6/mislabel_variants/rate_{10,25,50}.jsonl   declared-type flips
    │   ├── splits.json        dev/test ids for every set
    │   ├── annotation/        human and LLM review work (batch_01 ... batch_04, guidelines)
    │   ├── llm_outputs/       LLM, agent and Codex outputs; cannot be regenerated
    │   ├── prompts/           prompts given to the LLM sub-agents and Codex (record)
    │   └── reports/           statistics and notes per phase (v0.2)
    └── external/
        ├── wikicontradict/pairs.jsonl
        └── text2kgbench/sample.jsonl
```

All JSONL files are UTF-8 with LF line endings, one record per line. Document ids in the evaluation data are
`content/en/docs/<path>` (`id_prefix` in `dataset.yaml` + the path under `docs/`); paths in
`incoming_documents` are relative to the repository root (`datasets/k8s-t0/docs/...`).

## Adding a dataset

A data operation, not a code change:

1. Create `datasets/<name>/docs/` and copy the markdown files into it unchanged (any folder depth).
2. Add `datasets/<name>/dataset.yaml` if the files are not plain CommonMark or need an id prefix or scope rules
   (copy `datasets/k8s-t0/dataset.yaml` as an example). Without it, every `*.md` file is a document.
3. Put evaluation data for it, if any, in `eval/<name>/`.
4. Point a run config of agentic-knowledge-management at the folder (`dataset.root`).

Never edit files in `docs/` in place: a changed knowledge base is a new folder (for example
`datasets/k8s-<commit>/`), so results stay reproducible.

## Building the graph for k8s-t0

In agentic-knowledge-management (`dataset.root: ../kms-dataset/datasets/k8s-t0`,
`dataset.holdout: ../kms-dataset/eval/k8s-t0/rq1/link_masks.jsonl` for RQ1):

```powershell
uv run depgraph --config config/dev.yaml g0
uv run depgraph --config config/dev.yaml g1
```

## What moved in v0.3

| v0.2 | v0.3 |
| --- | --- |
| `experiment_set/existing_knowledge_base/` | `datasets/k8s-t0/docs/` |
| `experiment_set/incoming_documents/`, `experiment_set/README.md` | `eval/k8s-t0/incoming_documents/`, `eval/k8s-t0/README.md` |
| `data/processed/k8s/link_masks*.jsonl` | `eval/k8s-t0/rq1/` |
| `data/processed/k8s/{events,renames}.jsonl` | `eval/k8s-t0/rq2/` |
| `data/processed/k8s/synthetic_events.jsonl` | `eval/k8s-t0/rq3/` |
| `data/processed/k8s/mislabel_variants/` | `eval/k8s-t0/rq6/mislabel_variants/` |
| `data/processed/k8s/splits.json` | `eval/k8s-t0/splits.json` |
| `data/processed/{wikicontradict,text2kgbench}/` | `eval/external/` |
| `annotation/`, `data/llm_outputs/`, `prompts/`, `reports/` | `eval/k8s-t0/...` |
| `config/sources.lock.json` | `sources.lock.json` |
| `data/processed/MANIFEST.json` | `MANIFEST.json` |

Only at `v0.2` / `legacy/kmsdata`: `src/kmsdata` and `tests/` (including `rq2-score`, `materialize`,
`build-all`), `config/default.yaml`, the processed corpus (`documents`, `units`, `edges`; now built by
agentic-knowledge-management, identical in every field and id), RQ4 replay data, `experiment_set_replay/`
(384 Git events that need a corpus state after T0), and the RQ2 variants `events_single.jsonl` /
`events_rotated.jsonl` (rebuild with `kmsdata events` on that branch). CLARK-News has no licence and was never
committed.

## Loading the evaluation data

```python
import json
from pathlib import Path

EVAL = Path("eval/k8s-t0")

def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]

splits = json.loads((EVAL / "splits.json").read_text(encoding="utf-8"))
test_ids = set(splits["k8s_events"]["test"])

events = [e for e in read_jsonl(EVAL / "rq2" / "events.jsonl") if e["event_id"] in test_ids]
# Impact labels from people where they exist, otherwise from the LLM reviewers. Report main RQ2 results on
# these only (with a bootstrap CI); unreviewed silver events are a noisy upper bound.
reviewed = [e for e in events if e["gold_impact"]["quality"] != "silver" or "llm_quality" in e["gold_impact"]]

# contested events (cross-type conflicting edits) are not gold for any label; leave them out of RQ3 scores
synthetic = [e for e in read_jsonl(EVAL / "rq3" / "synthetic_events.jsonl")
             if e["event_id"] in set(splits["k8s_synthetic_events"]["test"]) and not e.get("contested")]
noisy = {r["event_id"]: r["declared_type_noisy"]
         for r in read_jsonl(EVAL / "rq6" / "mislabel_variants" / "rate_25.jsonl")}
```

An event's `parent_sha` is the corpus state the event applies to. Only events marked `unchanged_since_t0`
(10 of 394) can be scored on `datasets/k8s-t0` directly; those are the Git events in `incoming_documents`.
