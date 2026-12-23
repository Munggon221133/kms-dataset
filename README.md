# kms-dataset

Raw markdown datasets for the Agentic KMS research project, each in its own folder, with the evaluation data
built on them. The main dataset is the English Kubernetes documentation at T0 (2021-01-01, CC BY 4.0); two
public evaluation sets support it. What the data is, how it was made and its limitations:
[DATASET_CARD.md](DATASET_CARD.md). Licences and attribution: [DATA_LICENSES.md](DATA_LICENSES.md).

**This repository holds files only, no code.** Parsing, sections, links, the graph and every LLM step live in
[agentic-knowledge-management](https://github.com/munggonkbtg/agentic-knowledge-management), which reads a
dataset folder from here and never writes to it. The code that built the earlier releases (`kmsdata`) is kept
at tag `v0.2` and branch `legacy/kmsdata`.

Version: **v0.1 of this layout, in preparation.** No release tag has been made for it yet; the existing tags
`v0.1` and `v0.2` mark the earlier, code-based releases.

## Layout: one folder per dataset

```
kms-dataset/
├── README.md, DATASET_CARD.md, DATA_LICENSES.md   start here
├── MANIFEST.json              sha256 of every file in the dataset folders
├── sources.lock.json          pinned source versions
│
├── kubernetes/                Kubernetes English docs at T0
│   ├── dataset.yaml           name, licence, source commit, dialect (hugo), id prefix, scope rules
│   ├── docs/                  419 raw pages = content/en/docs/ at T0, stored byte for byte
│   ├── _site/i18n/en.toml     site file the Hugo dialect needs (i18n strings at T0)
│   └── eval/                  evaluation data; never fed to the graph builder
│       ├── README.md          how to run one incoming document against the knowledge base
│       ├── incoming_documents/  445 events: document.md, README.md, expected.json each
│       ├── rq1/               link_masks.jsonl, link_masks_no_anchor.jsonl (hidden links)
│       ├── rq1_second_tier/   work in progress: impact gold set that also covers units which depend on a
│       │                      changed fact without restating it. AI-judged pilot only, no human labels yet,
│       │                      not in MANIFEST.json; status in its README.md
│       ├── rq2/               events.jsonl (multi-file change events), renames.jsonl
│       ├── rq3/               synthetic_events.jsonl (additive / superseding / conflicting)
│       ├── rq6/mislabel_variants/rate_{10,25,50}.jsonl   declared-type flips
│       ├── splits.json        dev/test ids
│       ├── annotation/        human and LLM review work (batch_01 ... batch_04, guidelines)
│       ├── llm_outputs/       LLM, agent and Codex outputs; cannot be regenerated
│       ├── prompts/           prompts given to the LLM sub-agents and Codex (record)
│       └── reports/           statistics and notes from the earlier releases
│
├── kubernetes_test/           test subset: the 6 pages of kubernetes/docs/concepts/workloads/pods/, same bytes
│   ├── dataset.yaml           same as kubernetes/ except the name
│   ├── docs/concepts/workloads/pods/*.md
│   └── _site/i18n/en.toml     (evaluation data: use kubernetes/eval/)
│
├── eips/                      Ethereum Improvement Proposals at 2026-12-15 (CC0), plain CommonMark
│   ├── dataset.yaml           name, licence, source commit, dialect (commonmark), id prefix
│   ├── docs/                  626 raw proposals = EIPS/ at the source commit, without the 365 "Moved" stubs
│   └── eval/                  requires_edges.jsonl: 943 author-written dependency edges (front matter `requires`)
│
├── wikicontradict/eval/pairs.jsonl     external evaluation set (no markdown)
└── text2kgbench/eval/sample.jsonl      external evaluation set (no markdown)
```

Every dataset folder follows the same rule:

| Part | Required | What |
| --- | --- | --- |
| `docs/` | yes, for a markdown dataset | raw markdown files, unchanged, any folder depth |
| `dataset.yaml` | no | how to read `docs/`: dialect, id prefix, scope rules, licence, source. Without it, every `*.md` file is a plain CommonMark document |
| `_site/` | no | site files a dialect needs (for Hugo: i18n strings) |
| `eval/` | no | labels, events, masks; never read when the graph is built |

The graph builder reads only `docs/` and `_site/`. Document ids are `id_prefix` + the path under `docs/`
(`content/en/docs/...` for Kubernetes), the same ids the evaluation data uses. Paths inside
`incoming_documents` are relative to the repository root (`kubernetes/docs/...`).

`annotation/*/review.html` are the static forms the reviewers used to enter labels. They are kept as part of the
annotation record; they do not process any data.

## Adding a dataset

A data operation, with no code and no change to anything outside the new folder:

1. Create `<name>/docs/` (for example `fastapi/docs/`) and copy the markdown files into it unchanged.
2. Optional: add `<name>/dataset.yaml` if the files are not plain CommonMark, or if you want an id prefix, scope
   rules, licence or source recorded. Copy `kubernetes/dataset.yaml` as an example.
3. Optional: put the dataset's evaluation data in `<name>/eval/`.
4. Add its licence to `DATA_LICENSES.md`.
5. In agentic-knowledge-management, point a run config at the folder: `dataset.root: ../kms-dataset/<name>`.

Never edit files in `docs/` in place. A later snapshot of the same source is a new folder (for example
`kubernetes-2023/`), so earlier results stay reproducible.

## Test subset: kubernetes_test

`kubernetes_test/` is a small copy of `kubernetes/` for quick test runs of the graph pipeline (agentic-knowledge-
management's `config/dev.yaml` uses it). It holds the 6 pages of `concepts/workloads/pods/`, byte for byte and at
the same paths, so document ids match `kubernetes/` and its evaluation data (`kubernetes/eval/`) applies as is.
Links from these pages to other pages stay unresolved, because the other pages are not in the folder. Results on
it are a smoke test, not research results.

## Building the graph for Kubernetes

In agentic-knowledge-management, the run config has
`dataset: {root: ../kms-dataset/kubernetes, holdout: ../kms-dataset/kubernetes/eval/rq1/link_masks.jsonl}`.
Then:

```powershell
uv run depgraph --config config/dev.yaml g0
uv run depgraph --config config/dev.yaml g1
```

## What moved from v0.2

| v0.2 | now |
| --- | --- |
| `experiment_set/existing_knowledge_base/` | `kubernetes/docs/` |
| `experiment_set/incoming_documents/`, `experiment_set/README.md` | `kubernetes/eval/incoming_documents/`, `kubernetes/eval/README.md` |
| `data/processed/k8s/link_masks*.jsonl` | `kubernetes/eval/rq1/` |
| `data/processed/k8s/{events,renames}.jsonl` | `kubernetes/eval/rq2/` |
| `data/processed/k8s/synthetic_events.jsonl` | `kubernetes/eval/rq3/` |
| `data/processed/k8s/mislabel_variants/` | `kubernetes/eval/rq6/mislabel_variants/` |
| `data/processed/k8s/splits.json` | `kubernetes/eval/splits.json` |
| `annotation/`, `data/llm_outputs/`, `prompts/`, `reports/` | `kubernetes/eval/...` |
| `data/processed/wikicontradict/`, `data/processed/text2kgbench/` | `wikicontradict/eval/`, `text2kgbench/eval/` |
| `config/sources.lock.json`, `data/processed/MANIFEST.json` | `sources.lock.json`, `MANIFEST.json` |

Only at tag `v0.2` / branch `legacy/kmsdata`:
- `src/kmsdata` and `tests/` (including `rq2-score`, `materialize`, `build-all`) and `config/default.yaml`
- the processed corpus (`documents`, `units`, `edges`). agentic-knowledge-management now builds it from
  `kubernetes/`, identical in every field and id.
- RQ4 replay data and `experiment_set_replay/` (384 Git events that need a corpus state after T0)
- the RQ2 variants `events_single.jsonl` / `events_rotated.jsonl` (rebuild with `kmsdata events` on that branch)

CLARK-News has no licence and was never committed.

## Loading the evaluation data

```python
import json
from pathlib import Path

EVAL = Path("kubernetes/eval")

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

An event's `parent_sha` is the corpus state it applies to. Only events marked `unchanged_since_t0` (10 of 394)
can be scored on `kubernetes/` directly; those are the Git events in `incoming_documents`.
