# batch_03: more human review of Git impact sets (100 events)

Purpose: RQ2 can only report main results on reviewed events, and v0.1 had 30 events reviewed by a
person. This batch adds 100 events that **no one has reviewed yet**: none are in `batch_01` or
`batch_01h`. They were sampled the same way as batch_01, stratified by impact-set size and trigger folder
(`kmsdata annotate-build --batch batch_03 --n 100 --exclude batch_01 --exclude batch_01h`).

## What is in this folder

- `events/NNN.md`: 100 event files. Each shows the trigger change and the documents to judge, as they
  were before the change. Some documents are decoys (linked to the trigger but not edited); the
  answer key is in `../batch_03_key/`. Do not open it.
- `answers_template.csv`: one row per item.
- `review.html`: the same events in one offline page.

## For each reviewer

1. Read `../GUIDELINES.md`. The rules are the same as for batch_01.
2. Copy `answers_template.csv` to `answers_<your id>.csv` in this folder.
3. For every row, answer `yes`, `no` or `unsure`. Use `note` for the reason when it is not obvious.
4. Work alone. Do not open `../batch_03_key/`.

## Import

```powershell
uv run kmsdata annotate-import --batch batch_03 annotation/batch_03/answers_<id>.csv
```

With two answer sheets, pass both: the import reports kappa between them, and an impact document counts as
`yes` only when both reviewers say yes.
