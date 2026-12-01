# Dataset card: Agentic KMS evaluation data (v0.2)

## Summary

Evaluation data for research on a knowledge-management system that keeps a corpus of markdown
documents up to date. When a new or changed document arrives, the system must find the affected
documents and units, and decide whether the new content **adds to**, **supersedes** or **conflicts
with** the corpus. The main corpus is the English Kubernetes documentation. It is a real markdown
collection with full Git history, and it is used to build:

| Research question | Data |
| --- | --- |
| RQ1: cross-document dependency edges | rule-based graph (`CONTAINS`, `REFERENCES`) and 388 hidden links, in two variants (anchor kept / anchor neutralised) |
| RQ2: impact of a new document | 394 multi-file change events from Git. Impact sets reviewed by people for 130 events (30 by two people, 100 by one) and by LLMs for 150; 250 reviewed in all (178 in test), the other 144 unreviewed (silver). 10 events run on T0, the other 384 need the corpus at their base commit |
| RQ3: additive / superseding / conflicting | 437 synthetic events in the main set (124 facts): 315 standard (written by Claude) and 122 cross-type superseding new pages (written by GPT). Each was filtered by a model from the other family; 64 of them checked by people. 96 cross-type conflicting edits are kept apart as `contested`, and 2 oversized events are left out of `experiment_set/` |
| RQ4: incremental vs full rebuild | 2,647-commit replay sequence, 54 checkpoints, and `materialize` for any commit |
| RQ6: wrong declared document type | nested 10 / 25 / 50 % flips of `declared_type` |
| RQ3 (supporting) | WikiContradict pairs, Text2KGBench sample; CLARK-News (local only) |

RQ5 (multi-document questions) and human-labelled `DEPENDS` edges are out of scope.

## Sources

| Source | Version | Licence |
| --- | --- | --- |
| kubernetes/website, `content/en/docs/` | T0 `40728c2fbabd5facf6dae3028cb9aca0ed37e211` (state on 2021-01-01); history to `1d3e64d31f7f2fa48cfef7be690bc5d0bfd7e44f` (2026-11-30) | CC BY 4.0 |
| WikiContradict (IBM Research) | HF revision `c20e361f985ed480a659b35d98b49f2311fcd174` | MIT (passages: Wikipedia, CC BY-SA 4.0) |
| Text2KGBench | Zenodo 7916716 | treated as CC BY-SA 4.0. The DBpedia-WebNLG part may be non-commercial. |
| CLARK-News (ERASE repository) | `b93f898780b3cf40fedd4e9a00c51af9a27688bc` | none found, so not redistributed |

**Attribution.** Contains material from the Kubernetes documentation
(https://github.com/kubernetes/website), © The Kubernetes Authors, licensed under CC BY 4.0. The
content was split into units, normalised, and in synthetic events edited or extended with fictional
changes. Other attributions are in `DATA_LICENSES.md`.

## How it was built

All steps are deterministic unless marked as LLM or human. Run `kmsdata build-all` to rebuild every
output from `data/raw/` and the stored LLM and human answers; no model calls are made. The LLM, agent
and Codex outputs, which cannot be regenerated, are in `data/llm_outputs/` (`7.2_fact_confirm/`,
`7.3_triggers/`, `7.4_blind_check/`); human answers are in `annotation/`. `prompts/codex_*.md` still name
the old `data/interim/llm_agent/` paths, as the record of the prompts that were given.

1. **Scope** (decided by the researcher after the Phase 2 exploration): only narrative pages. Generated
   API, config and CLI references, feature-gate pages, the glossary and the metrics list are excluded.
   419 pages remain at T0.
2. **Units** (Phase 3): document, then section (heading up to the next heading), then block (paragraph,
   list, code block, table). Hugo shortcodes are unwrapped, turned into links, or replaced by named
   placeholders. Sections reconstruct each page exactly.
3. **Graph** (Phase 4): `CONTAINS` tree and `REFERENCES` edges from links, ref shortcodes and redirects;
   99.2% of internal links resolve. 20% of cross-document links are hidden for RQ1, stratified by folder.
4. **Change events** (Phase 5): one event per merged PR on `main` (first-parent diff). Named filters
   remove merges, out-of-scope, format-only, link-only, trivial (< 5 tokens), bulk (> 10 files), reverts
   and delete-only commits; every rejected commit is logged with its rule. The trigger is the file with
   the most changed tokens, and the other files form the silver impact set.
5. **Impact review** (Phase 6):
   - **LLM reviewers:** 150 events, blind, with 2 decoys each. Reviewed by Claude Opus and Claude Sonnet,
     and by OpenAI Codex as a third reviewer. Kappa on yes/no: 0.91 between the two Claude models,
     0.76–0.78 between Claude and Codex.
   - **Human, 30 of the LLM-reviewed events:** two people (H1, H3), each blind to the other. Human–human
     kappa on yes/no 0.66 (119 items). An impact document counts as `yes` only when both agree; the
     combined human labels agree with the Claude consensus at kappa 0.95 on the 96 items both decided.
   - **Human, 100 new events (`batch_03`):** one person (H4), with the same blind protocol and decoys.
     12 of 150 decoys (8%) and 53 of 208 co-edited documents (25%) were judged to need the change.
   - **Outcome:** only about 30–50% of co-edited files were judged to really need the change.
6. **Synthetic events** (Phase 7):
   - **Candidates (7.1, no LLM):** facts that 2–15 pages repeat (inline code, versions, quantities).
   - **Confirmation (7.2, LLM):** Claude Sonnet sub-agents in Claude Code confirmed 126 facts; the minimum
     was lowered to 2 documents by the researcher.
   - **Generation (7.3, LLM):** the same sub-agents wrote three triggers per fact. Additive and conflicting
     are new pages; superseding is an edited copy of the real page with "starting with v1.21".
   - **Blind check (7.4):** OpenAI Codex labelled each trigger against one existing passage without seeing
     the label. 315 of 375 matched and were kept.
   - **Human check (7.5):** one person verified 48 kept events (16 per label) and confirmed all 48 labels.
   - **Cross-type events (v0.2, 7.3x–7.5x):** so that the label no longer follows the document type, OpenAI
     Codex (`GPT-6 (Codex), 2026-11-30`, prompt `trigger_generate_crosstype_v2`) wrote, per fact, a
     conflicting edit of the real page (no version, no recency words) and a superseding new page. A first
     round was rejected (template pages, wrong values; archived in `data/llm_outputs/7.3x_rejected/`).
     Content checks (minimal edit, values, no template text, every sentence stating the fact changed)
     passed 123 edits and 124 pages. Claude Sonnet 5.5 sub-agents then labelled them blind
     (`prompts/claude_7.4x_check_v1.md`): superseding 122/124 and conflicting 96/123 matched and were kept.
   - **Human check of the cross-type events (`batch_04`):** two people (H5, H6), 16 events per label.
     Both accepted the superseding label for 14 of 16. For the conflicting edits, both accepted the label
     for only 3 of 16 (H5 5, H6 7; kappa 0.46 on `label_correct`): an edit that changes the value
     throughout a page with no version reads as the page owner's update, not a contradiction. The 96
     conflicting edits are therefore flagged `contested: true`. They stay in `synthetic_events.jsonl` for
     separate analysis but are left out of the main set, `experiment_set/` and the label statistics.
7. **Label noise** (Phase 8): `declared_type` flipped at 10 / 25 / 50 %, nested, stratified by source,
   type and label.
8. **External sets** (Phase 9): converted without altering text, keeping original ids.
9. **Splits and replay** (Phase 10):
   - **Splits:** dev/test about 30/70. Git events are split by time (cut 2022-05-30). Synthetic events are
     split by fact, link masks by source page, and the rest by seeded hash.
   - **Replay:** all test-period commits that change in-scope pages, including filtered ones, with
     checkpoints every 50 commits.

Prompts are in `prompts/`; the LLM reviewer brief and the human guidelines are in `annotation/`.

## Statistics

See `reports/final_stats.md` (records per file and split) and the per-phase reports in `reports/`.

## Known limitations

- **Silver impact sets are noisy.** Co-edited files are often unrelated clean-ups. Use
  `gold_impact.human_labels` / `quality` (people, 130 events) or `llm_labels` / `llm_quality` (150 events).
  Unreviewed events remain `silver`.
- **Reviewed RQ2 events are limited.** 250 of 394 events are reviewed (130 by people, 120 more by LLMs
  only). Event-level verdicts from people are 39 gold and 77 rejected; the rest are mixed. 220 events have a one-document impact set. Report main RQ2
  results on reviewed events only, with a 95% bootstrap CI (`kmsdata rq2-score`), and report silver
  events separately as a noisy upper bound.
- **LLM-based labels.**
  - **Shared model family:** most LLM labels come from Claude models, which may share errors.
  - **Circularity:** if the system under test also uses Claude, Claude-made labels and texts give a
    circular evaluation. Test with models from at least two families and report them separately;
    `generator_family` in `experiment_set/incoming_documents/index.jsonl` gives the family that wrote
    each synthetic document. The 7.4 filter used a model from another family (Codex); its exact model
    version was not recorded. The cross-type pages were written by Codex and filtered by Claude Sonnet 5.5.
    Two of them record the generator as `GPT-6 (Codex)` without the date the other 120 carry.
- **Human–human agreement is moderate and measured on few events** (RQ2: kappa 0.66, H1 vs H3 on 30
  events; cross-type synthetic check: kappa 0.46, H5 vs H6 on 32 events). The 100 `batch_03` events and
  the 48 standard synthetic checks (7.5) have one person each.
- **Synthetic text quality.** Reviewers judged half of the cross-type documents not to read naturally
  (`reads_naturally` yes from both for 15 of 32), mostly small logic or wording slips in the pages.
- **Synthetic surface cues.**
  - **Label still partly follows document type.** Superseding now comes both as new pages (122) and as
    edited pages (97), so a type-only baseline drops from accuracy 0.676 to 0.501 and its superseding
    precision from 1.000 to 0.501. But every `existing_knowledge_update` event in the main set is still
    superseding, because the conflicting edits were contested (see Phase 7 above): a type-only system
    gets that type right for free. Report RQ3 per label and per declared type, and compare with the
    type-only baseline in `reports/final_stats.md`.
  - **Contested conflicting edits.** People read an unannounced value change in an existing page as an
    update. Whether a system should call such an edit `superseding` or `conflicting` is an open question;
    the 96 `contested` events can be used to study it, but not as gold for either label.
  - **Recency words.** Superseding triggers, edited or new, state the version explicitly, which a system
    can match without understanding the change.
  - **Small impact sets.** With the fact minimum lowered from 3 to 2 documents, most synthetic impact
    sets have 1–2 documents (main set: 59 with one, 174 with two, 67 with three; additive has none).
    Report results by impact-set size.
  - **Oversized triggers.** Two superseding events edit release-notes pages (~70k tokens each). They are
    flagged `oversized_trigger` and left out of `experiment_set/` (`synthetic.max_trigger_tokens`).
  - **Label balance:** the main set is unbalanced (additive 116, superseding 219, conflicting 102); report
    per-label or macro scores.
- **Few Git events can be scored on the T0 graph alone.** Only 10 of 394 touch nothing that changed
  after T0; those are in `experiment_set/`. The other 384 are in `experiment_set_replay/` and must be
  scored on the corpus at `parent_sha` (`kmsdata materialize`). `kmsdata validate` fails if an event
  in `experiment_set/` needs a page that is not in its T0 knowledge base.
- **Scope choices.** Narrative pages only; links into excluded pages (mostly the glossary) produce no
  edges. Facts were limited to strings repeated across pages, which favours flags and field names.
- **Numbers that are estimates.** All thresholds (filters, 3→2 document minimum, mask rate, split
  fraction) are the plan's or the researcher's choices, not values from literature.

## Reproducibility

- Seed 13 is used everywhere. Outputs are written with LF line endings. `data/processed/MANIFEST.json`
  holds the sha256 of every file.
- `kmsdata build-all` run twice gives identical files.
- `kmsdata validate` checks the schemas and the cross-file rules of every phase.
- Software versions are pinned in `uv.lock`; Python and package versions are listed in
  `reports/final_stats.md`.
