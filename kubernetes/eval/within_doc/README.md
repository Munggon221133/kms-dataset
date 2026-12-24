# Within-document impact cases (pilot)

Task: one section of a page changes (the trigger). Which other sections of the same page have to be looked at?
This is the task LEDGER (Findings of ACL 2026) works on; the other labels of this dataset are across documents.

**Status: pilot, not gold.** A person has checked 6 Git cases; the rest are AI labels. Use the numbers to see a trend only.

## Files

| File | What |
|---|---|
| `cases.jsonl` | one case per row: `case_id, source, split, doc_id, trigger_section, gold_sections, drop_sections, query_full, query_diff, label_quality, provenance` |
| `review_claude.jsonl` | the AI review of the Git cases: `case_id, section, label, reason, quote` |
| `review_human.jsonl` | the owner's labels (8 pairs, 2026-12-24), same fields; they replace the AI's for the same case and section |
| `review_pack.md` | the Git cases with their diffs, for reading |

Built by `experiments/impact/within_doc.py build` in the agentic-knowledge-management repository (and `review-pack`).
Rebuild after any change to a review file.

## Sources

- `fact` (73 cases; 20 dev, 53 test): a confirmed fact of `data/interim/target_facts.jsonl` that is stated in two or more
  sections of one page. Each of these sections is the trigger once; the gold is the other sections that state the fact.
  The query is the trigger's text with the fact's value replaced by the new value of the superseding synthetic event.
  Split = the fact's split. These cases repeat a literal value, so word matching (BM25) finds them easily.
- `git` (86 cases; 52 dev, 34 test): a commit that changed 2 to 5 sections of one page. The trigger is the changed
  section with the most changes (and added text); the query is the trigger's new text / changed lines only.
  - 18 cases are on pages that are still as at T0.
  - 68 cases are on pages that changed after T0. They are kept only when the trigger section reads at T0 exactly as
    it did just before the commit, so the T0 knowledge base is a fair "before". A co-edited section that differs at
    T0 goes to `drop_sections`. The page before the commit is downloaded from kubernetes/website at the parent
    commit (`within_doc.py fetch-parents` -> `data/interim/within_doc_parents/<event_id>.md`, 1,641 pages, CC BY 4.0).

  The other changed sections were reviewed one by one:
  - `must_update`: left as it was, the section would be wrong or inconsistent after the trigger's change -> gold;
  - `independent_edit`: a separate change (typo, formatting, style, unrelated addition) -> not gold;
  - `unsure` -> `drop_sections`: ranked, then left out of the scores.

  Review result (123 pairs): 20 `must_update`, 94 `independent_edit`, 9 `unsure`.
  Only **15 Git cases have gold** (12 dev, 3 test); 6 of them were checked by the owner.

## Limits

- One AI judge (Claude Fable 5.2, 2026-12-24) labelled the Git cases, and Claude also wrote most synthetic data of this
  dataset. A person has to check before any claim is made.
- Sections changed in the same commit are the only gold candidates of a Git case: a section that should have changed
  but did not is counted as a false alarm.
- 15 scorable Git cases are too few for any conclusion; the fact cases test restated values, not dependencies.
- The unit is a section; LEDGER works on paragraphs.
