# Phase 5 notes (hand-written, not regenerated)

## Rule interpretations

- One event = one first-parent commit on `main` diffed against its first parent (one merged PR).
  `merge` rejects only commits with no file changes at all (60). `bot` tests the PR author parsed from
  the merge message; there were no bot PR authors in range.
- `format_only` also covers front-matter-only edits: every unit's normalized text is unchanged.
- `revert`: a commit whose PR title starts with "Revert", or a PR whose number or quoted title is
  named by such a commit. Titles vary ("Revert \"...\"", "Reverts PR 56329", "Revert pull request
  53679"); a revert that names neither number nor title is not linked to its original.
- `delete_only` is a new rule (not in the plan): every changed in-scope file was deleted, so there is
  no trigger document with new content.
- A file moving into or out of scope (path or `auto_generated` change) counts as added or deleted.
- Unit diff pairs identical content first, then by `unit_id`, so inserting a paragraph does not mark
  later paragraphs as changed although their ordinal ids shift.
- `gold_impact` ids are parent-side ids. A non-trigger file that is new in the commit cannot be in
  `doc_ids` (it does not exist at `parent_sha`); it goes into the extra field `new_doc_ids`.
  `unit_ids` = modified + deleted units + the parent-side sections that received new units
  (`insert_points`). Per-file detail is in `gold_impact.per_doc`.
- Normalization uses `i18n/en.toml` at T0 for every snapshot, so UI-string edits never show up as
  content changes. Phase 10 `materialize` must do the same.

## Findings for the researcher

1. **394 multi-file events, below the 500 default threshold.** The pre-filter estimate after Phase 2 was 487.
2. **Mechanical edits still pass the `trivial` rule.** The rule sums tokens over all files (>= 5).
   In the 15-event sample, about 5 look mechanical: link/anchor fixes, "JavaScript" spelling,
   shortcode options. 89 events have at least one file with <= 5 changed tokens. 55 PR titles
   contain typo/link/format/style words. Options:

   | rule | events kept |
   | --- | --- |
   | current: total >= 5 tokens | 394 |
   | total >= 20 | 360 |
   | every file >= 5 tokens | 316 |
   | every file >= 10 tokens | 288 |
   | every file >= 20 tokens | 242 |

   Phase 6 human review will also mark some events `rejected`. No threshold was changed here.
3. **Only 10 of 394 events (2.5%) are `unchanged_since_t0`.** "Unchanged" means no commit of any
   kind touched the trigger or impact files between T0 and the event, and most files are touched
   within months. RQ2 therefore cannot run on the T0 graph alone. Each event needs the corpus
   materialized at its `parent_sha` (planned for Phase 10), or a weaker definition (for example
   "the impacted units are unchanged since T0").
4. 2,349 single-file events and 710 renames under the docs root were recorded.
