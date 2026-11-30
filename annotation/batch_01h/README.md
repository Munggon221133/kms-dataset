# batch_01h: human check of the LLM review (30 events, 119 items)

Purpose: measure how far the LLM reviewers' labels (batch_01) can be trusted, by having people
answer the same question on a subset. The paper can then report human–human and human–LLM agreement.

## What is in this folder

- `events/NNN.md`: 30 event files, copied unchanged from `batch_01/events/` (same numbers).
- `answers_template.csv`: 119 rows, one per item.
- The events were picked equally from the three LLM verdicts (10 where the LLMs confirmed every
  impact document, 10 where they rejected every one, 10 mixed or disputed). Which event is in which
  group is in `../batch_01h_key/`. Do not open it.

## For each reviewer

1. Read `../GUIDELINES.md`. The rules are exactly the same as for batch_01.
2. Copy `answers_template.csv` to `answers_<your-name>.csv` in this folder.
3. For every row, answer `yes`, `no` or `unsure`. Use `note` for the reason when it is not obvious.
4. Work alone. **Do not open** any of these, because they contain the LLM answers or the key:
   - `../batch_01/llm/`
   - `../batch_01/answers_llm_*.csv`
   - `../batch_01_key/`
   - `../batch_01h_key/`
   - `../../reports/annotation_batch_01_llm.*`

Expected effort: 119 items. Most documents can be judged by searching (Ctrl+F) for the terms in the
trigger diff, so about 2–4 hours per person. That is my estimate, not a measurement.

## After both sheets are done

```powershell
uv run kmsdata annotate-import annotation/batch_01h/answers_A.csv annotation/batch_01h/answers_B.csv --batch batch_01h
```

```powershell
uv run kmsdata annotate-compare
```

The first command computes human–human Cohen's kappa. For the 30 events, it also sets
`gold_impact.quality` to `gold` or `rejected` where both people agree on every impact document.
These are real human labels. The second command writes `reports/compare_batch_01h_vs_llm.json`:
item-level agreement and kappa between the human and LLM verdicts, split by impact vs decoy, and
event-level agreement.

With only one reviewer, the import still works. Each answer then counts as the human verdict, and
no human–human kappa is reported.
