# kms-dataset

Builds the experimental dataset for the Agentic KMS research project from the
Kubernetes documentation (CC BY 4.0) plus three supporting public datasets.

Status: Phases 0–4 implemented. Decisions after Phase 2 (2026-11-30): narrative
scope (see `sources.k8s.scope_exclude_*` in config), T0 = last mainline commit
before 2021-01-01 (`40728c2fba`), end = `1d3e64d31f`.

## Install

```powershell
uv sync
```

## Run

```powershell
uv run kmsdata acquire     # Phase 1: download raw data into data/raw/
uv run kmsdata explore     # Phase 2: write reports/exploration.md
uv run kmsdata parse       # Phase 3: documents.jsonl, units.jsonl at T0
uv run kmsdata graph       # Phase 4: edges.jsonl, link_masks*.jsonl
uv run kmsdata validate    # check processed files against schemas
uv run pytest              # tests
```

All tunable values live in `config/default.yaml`. Pinned source versions
(commit SHAs, dataset revisions) are written by `acquire` to
`config/sources.lock.json`. `data/raw/` and `data/interim/` are not committed.
