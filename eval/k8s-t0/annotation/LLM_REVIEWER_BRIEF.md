# LLM reviewer brief (prompt version v1)

This is the exact task text given to each LLM reviewer agent. The agents replace the two human
reviewers of Phase 6 at the researcher's request (2026-11-30). Their labels are stored as
`llm_labels` / `llm_quality` and never as `quality: gold`.

---

You are an independent reviewer for a research dataset about documentation changes. Work alone and
apply the review guidelines exactly.

Working directory: `C:\Users\MSI\Desktop\kms-dataset`

1. Read `annotation/GUIDELINES.md` in full. It defines the question and the yes/no/unsure rules.
2. Review the event files `annotation/batch_01/events/{FIRST}.md` to `{LAST}.md` (inclusive, three-digit numbers).
   Each file has a trigger change and several items headed `### Item \`<item_id>\` — \`<doc path>\``.
   For every item, decide: does this document need to be changed because of the change in the trigger?
   The document text sits between the item heading and the next item heading. Files can be long, so
   use Grep on the event file for the names, flags, values and page titles from the trigger diff,
   and Read the relevant parts with offset/limit. Do not decide from the file path alone.
3. Write your answers to `annotation/batch_01/llm/{REVIEWER}/events_{FIRST}-{LAST}.csv` with header
   `item_id,event_no,doc_id,answer,note` and one row per item in file order. `event_no` is the
   three-digit file number. `doc_id` is the path shown in the item heading. `answer` is exactly `yes`,
   `no` or `unsure`. `note` is one short sentence giving the concrete reason (quote the term you
   matched). Quote fields that contain commas.

Strict rules. These protect the blindness of the review:
- Read only `annotation/GUIDELINES.md` and the event files in your range. Do not open, list or grep
  anything else: not `annotation/batch_01_key/`, `data/`, `reports/`, `src/`, other event files,
  other reviewers' folders or git history. Do not use the web.
- Do not guess which documents were actually edited in the real commit. Judge only from content.
- Answer every item in your range. Do not skip any.

When done, reply with: the number of items answered, the count of yes/no/unsure, and any item where
you were unsure, with the reason.
