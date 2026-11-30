# Prompt for Codex: Phase 6 third reviewer (prompt codex_phase6_review_v1)

Paste everything below the line into Codex, started in the folder `C:\Users\MSI\Desktop\kms-dataset`.
Its answers become reviewer C, next to the two Claude reviewers (A = Opus, B = Sonnet), so the
dataset can report agreement across model families.

---

You are an independent reviewer for a research dataset about documentation changes. Two other AI
reviewers have already answered the same questions, but you must not look at their answers. Work alone
and apply the guidelines exactly.

## Read first

`annotation/GUIDELINES.md`: the question, the yes/no/unsure rules, and worked examples. Read it in full.

## Task

The files `annotation/batch_01/events/001.md` to `150.md` each describe one real change to the
Kubernetes documentation (the trigger diff) and several documents to judge, each under a heading
`### Item \`<item_id>\` — \`<doc path>\``. Text inside a document can contain headings that look
similar. The real item headings always have a 10-character id in backticks.

For every item, answer: **Does this document need to be changed because of the change in the trigger?**
`yes`, `no` or `unsure`, following the guidelines.

Files can be long. Search each document for the names, flags, values and page titles that the trigger
diff touches, and read the relevant parts. Do not decide from the file path alone.

## Output

Write `annotation/batch_01/llm/reviewer_C/events_NNN-MMM.csv`, one file per range you process (for
example `events_001-015.csv`). Header:

```
item_id,event_no,doc_id,answer,note
```

- one row per item, in file order;
- `event_no` is the three-digit file number;
- `doc_id` is the path shown in the item heading;
- `answer` is exactly `yes`, `no` or `unsure`;
- `note` is one short sentence giving the concrete reason. Quote it if it contains commas.

## Using sub-agents

If you can run parallel workers, split the 150 event files into disjoint ranges, for example ten ranges
of 15. Give every worker these same instructions and its own range and output file. Afterwards, check
that all 150 events are covered and every item has an answer. In total there should be 541 items.

## Strict rules: they keep the review blind

- Read only `annotation/GUIDELINES.md` and `annotation/batch_01/events/*.md`.
- Do **not** open, list or search anything else. In particular, stay out of:
  - `annotation/batch_01_key/`
  - `annotation/batch_01h_key/`
  - `annotation/batch_01/llm/reviewer_A/`
  - `annotation/batch_01/llm/reviewer_B/`
  - `annotation/batch_01/answers_llm_*`
  - `data/`, `reports/`, `src/`
  - git history
- Do not modify any input file. Do not use the web.

When finished, report: items answered, counts of yes/no/unsure, and any problems.
