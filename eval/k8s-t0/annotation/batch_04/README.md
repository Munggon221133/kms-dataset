# batch_04: human check of the cross-type synthetic events (32 items)

These synthetic documents break the link between label and document type, so a system can no longer
guess the label from `new_knowledge` / `existing_knowledge_update` alone:

- `conflicting` uploaded as `existing_knowledge_update`: an edited page that states a different value,
  with no sign of which value is newer.
- `superseding` uploaded as `new_knowledge`: a new page that states a new value and says from when it applies.

Each item shows the intended label, the type it is uploaded as, the fact, one existing passage, and the
new document.

## For each reviewer

1. Copy `answers_template.csv` to `answers_<your id>.csv`.
2. `label_correct`: yes / no / unsure. Is the intended label right for this document?
   **Watch for one risk in particular.** An edit of an existing page that changes a value may read as an
   implicit update (superseding) even with no date or version. Answer `no` if you would read the edit as
   the owner updating the value.
3. `reads_naturally`: yes / no. Does it read like real Kubernetes documentation?
4. Work alone. Use `note` for the reason when you answer `no` or `unsure`.

## Import

`uv run kmsdata import-batch02 --batch batch_04 annotation/batch_04/answers_<id>.csv` (`build-all` imports
every `answers_*.csv` in this folder).
