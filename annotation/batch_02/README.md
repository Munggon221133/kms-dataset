# batch_02: human check of synthetic documents (plan 7.5)

48 items (16 additive, 16 superseding, 16 conflicting), sampled from the 315 synthetic events that
passed the 7.4 blind check. Unlike batch_01, the intended label **is shown**: your task is to verify it.

Each file in `items/` has:
- the intended label and what it means;
- the fact, with its old and new value;
- the existing passage from the documentation;
- the new page (or the edited page, for superseding).

Copy `answers_template.csv` to `answers_<your-name>.csv` and fill two columns per row:

| Column | Answer | Question |
| --- | --- | --- |
| `label_correct` | `yes` / `no` / `unsure` | Is the intended label right for this new page against the existing passage? See the definitions below. |
| `reads_naturally` | `yes` / `no` | Does the new page read like a real Kubernetes documentation page? Ignore that the change itself is fictional. |

Use `note` for any problem, especially when you answer `no`.

## Definitions

- **additive:** the new page adds information about the same thing and does not change or contradict
  the existing passage.
- **superseding:** the new page gives a different value or behaviour **and** clearly says it replaces
  the old one, for example from a given version, or that the old way is no longer supported.
- **conflicting:** the new page gives a different value or behaviour with **no** indication of which is
  newer or correct.

Answer `no` for `label_correct` also when the new page does not really address the fact in the existing
passage.

Expected effort: about 1–2 hours. Records that pass get `human_verified: true` in
`synthetic_events.jsonl`. The import step is not written yet; it will be written when answers exist.
