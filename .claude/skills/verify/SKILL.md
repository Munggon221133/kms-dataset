---
name: verify
description: How to verify a change in kms-dataset at its real surface (the kmsdata CLI), not by running tests.
---

# Verifying changes in kms-dataset

The surface is the `kmsdata` CLI (Windows, Git Bash). Needs `data/raw/` (run `uv run kmsdata acquire` once).

## Main check: full rebuild

```bash
uv run kmsdata build-all          # ~6.5 min; prints one line per step, then manifest_sha256
uv run kmsdata validate           # schema + cross-file rules; ends "cross-file rules: 0 failing"
```

Pass condition: `manifest_sha256` matches `data/processed/MANIFEST.json` as committed, and
`git diff --ignore-cr-at-eol` is empty. The tag `v0.1` manifest is `ed18da4a…`.

## Gotchas

- `git status` shows many `M` files after a run. On Windows, reports written with `write_text` get CRLF.
  `.gitattributes` normalizes them, so check content with `git diff --ignore-cr-at-eol`, then restore
  with `git checkout -- .` once that diff is empty.
- `build-all` finds human answer sheets by pattern (`annotation/batch_02/answers_*.csv`, excluding the
  template). An extra CSV in that folder counts as one more reviewer.
- Never run `annotate-build --force` or `synth.export_check(force=True)` to check something: they delete
  and regenerate review folders, and `data/llm_outputs/7.4_blind_check/` holds the stored Codex answers.
  Without `--force` they refuse when the output exists, which is a safe probe.
- Import commands with a missing file exit 2 with a one-line `answer file not found` error.

## Narrow checks

- Human answers: `uv run kmsdata import-batch02 annotation/batch_02/answers_H2.csv` gives 48/48 labels ok;
  `uv run kmsdata annotate-import annotation/batch_01h/answers_H1.csv --batch batch_01h` gives 11 gold,
  16 rejected.
- Corpus at a commit: `uv run kmsdata materialize --sha <sha>`. At T0 its output equals
  `data/processed/k8s/{documents,units,edges}.jsonl` byte for byte.
- Review pages: serve `annotation/` over HTTP (`python -m http.server --directory annotation`). The
  browser pane will not open `file://` paths.
