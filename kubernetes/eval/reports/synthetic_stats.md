# Phase 7.3 synthetic events (before the 7.4 blind check)

Generator: Claude Sonnet sub-agents in Claude Code (prompt `prompts/trigger_generate_v1.md`), 25 agents
of 5–6 facts each, plus a 3-fact pilot. Sub-agent tokens: about 2.5M. Work folders:
`data/llm_outputs/7.3_triggers/<fact_id>/` (pilot folders were deleted in v0.2).

## Output

`data/processed/k8s/synthetic_events.jsonl`: **375 events** (125 facts × additive / superseding /
conflicting). All pass the `SyntheticEvent` schema (`kmsdata validate`). Not yet human-verified
(`human_verified: false`).

| Label | Trigger | declared_type | gold_impact |
| --- | --- | --- | --- |
| additive | new page in the source page's folder | new_knowledge | empty; `related_units` = mentions of the fact |
| superseding | the real source page, edited in place, with an explicit "Starting with Kubernetes v1.21" statement | existing_knowledge_update | mention units in the other pages |
| conflicting | new page stating a different value with no recency signal | new_knowledge | all mention units |

Deviations from the plan:
- **Minimum documents per fact lowered from 3 to 2** (researcher, 2026-11-30): 126 facts instead of
  55. For 2-document facts, superseding has an impact set of 1 document.
- **One duplicate fact dropped after generation**: `--cascade=false` appeared twice with the same
  statement. 3 events were removed; see `data/interim/synthetic_excluded.jsonl`.
- Superseding pages edit only the one source page. Other pages that state the fact are the gold impact,
  as intended.

## Automatic checks (plan 7.4 steps 1, 2, 4; no LLM)

Stored per event in `auto_check_flags`. Nothing was dropped on these flags. Most are false positives:

| Flag | Events | Reading |
| --- | --- | --- |
| new_value_missing | 30 | mostly the agent wrote the new value as a description rather than an exact string |
| old_value_present (conflicting) | 8 | mostly short common values (`Always`, `Delete`, `1`) that appear elsewhere on the page |
| forbidden_words (conflicting) | 4 | real but minor: "starting" or "new" elsewhere on the page, not next to the fact |
| other_facts | 190 | another fact's distinctive value appears (`k8s.io/`, `/etc/kubernetes/pki`, `kubectl delete`); common in these docs, so weak evidence |

**Label tells (step 4).** Words over-represented per label are in `reports/synthetic_autocheck.json`.
- **superseding:** "starting", "now", "longer" ("no longer"). The label is defined by such signals, so
  this is expected.
- **Real page vs new page:** a more important tell. Superseding triggers are real pages with Hugo
  shortcodes (`feature-state`, `param`). Additive and conflicting pages are new and short
  (`weight`, `whatsnext`, `heading`). Their trigger status (M vs A) and `declared_type` also differ.
- **Consequence:** a system could separate superseding from the rest without understanding the content.
  Additive and conflicting share their surface tells, so separating those two does require reading.

## 7.4 step 3: blind check by an independent model (done 2026-11-30)

Checker: OpenAI Codex with prompt `prompts/codex_7.4_check_v1.md`; the model version was not recorded.
It saw each trigger page next to one existing passage that states the fact, without the intended label.
It answered all 375 items with no format errors, and 1 item was marked low confidence. Results are in
`reports/synthetic_blind_check.json`.

| Intended label | Matched | Mismatch rate | Main mismatches |
| --- | --- | --- | --- |
| additive | 116 / 125 | 7.2% | unrelated 6, conflicting 3 |
| superseding | 97 / 125 | 22.4% | unrelated 15, additive 12 |
| conflicting | 102 / 125 | 18.4% | additive 19, unrelated 4 |

Codex's reasons show what the mismatches are:
- **superseding → unrelated:** the passage comes from another page and covers a different side of a
  loosely grouped fact.
- **conflicting → additive:** the new value appears only in an example and does not contradict the
  passage.

Both point to weak facts from 7.2 rather than checker errors.

As the plan requires, only matching records are kept: **`synthetic_events.jsonl` now holds 315 events**
(additive 116, superseding 97, conflicting 102). All 375 events, each with its `blind_check` result, are
in `data/interim/synthetic_events_all.jsonl`.

The three labels are no longer balanced, so evaluation should report per-label metrics or macro-averages.

## 7.5 human check

48 items (16 per label) are in `annotation/batch_02/`. Not yet reviewed.

## v0.2: cross-type events (7.3x, 7.4x, batch_04)

| Step | superseding (new page, `new_knowledge`) | conflicting (edited page, `existing_knowledge_update`) |
| --- | --- | --- |
| Content checks passed (round 2, Codex) | 124 / 124 | 123 / 124 |
| Blind check matched (Claude Sonnet 5.5) | 122 / 124 | 96 / 123 (additive 14, unrelated 13) |
| Human check, both reviewers accept (H5, H6) | 14 / 16 | 3 / 16 |
| Used | main set | `contested: true`, not in the main set |

- Prompts: `prompts/trigger_generate_crosstype_v2.md` (generation), `prompts/claude_7.4x_check_v1.md`
  (blind check). Rejected rounds: `data/llm_outputs/7.3x_rejected/`.
- Conflicting mismatches in the blind check mostly paired an edited page with a passage from another page on a
  different subtopic, so the checker could not connect them.
- Human reviewers: kappa 0.46 on `label_correct`; both said `reads_naturally` yes for 15 of 32. Their reason
  for rejecting conflicting edits was the same: a value changed consistently across a page, with no version,
  reads as the owner's update. Two edits also carried an implicit time signal the content checks missed (a
  deprecation note naming a version; a fact whose value is itself a version).
- Effect on the shortcut: type-only baseline accuracy 0.676 (v0.1) → 0.501 (main set); see
  `reports/final_stats.md`.
