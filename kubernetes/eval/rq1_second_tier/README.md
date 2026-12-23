# RQ1 second-tier impact gold set (work in progress)

Gold set for impact finding that also covers units which depend on a changed fact without restating it
("second-tier", T2). Design, definitions and annotation guideline: Claude Doc
"Gold set ใหม่สำหรับวัดผลกระทบ (RQ1): second-tier impact" (2026-12-21).

This folder only adds files. It does not change `incoming_documents/` or any other existing file.

## Status (2026-12-23)

| Part | Status |
| --- | --- |
| Facts and candidate pools | 70 facts, 3,750 candidates (P0-P4, P6 with REFERENCES only). P2 is missing for one fact; P5 and the DEPENDS part of P6 are not done |
| AI judges, pilot (10 DEV facts) | Done in `ai_pilot_v2/`: Judge A (`claude-opus-5-6`) and Judge B (`gpt-6.3-astra`), 1,479 units each. Their agreement is computed and kept private (`ai_pilot_v2/internal/private_agreement/`) |
| Human annotation, pilot | Not started. Deferred until after the first results presentation (2026-12-24), as agreed with the research advisor. Packages for A1 and A2 are ready |
| Scoring of methods against these labels | Not done. No retrieval or graph method has been scored on the AI labels yet |
| DEPENDS round of the pilot | Not run. The edge files of the 15-page pilot graph are available (see `ai_pilot_v2/DEPENDS_GRAPH_ARTIFACTS.md`); the full G3 / G4 run is still in progress |
| Main set (60 TEST facts) | Not started: no AI judge and no person has labelled it |

The AI labels are provisional and are not gold. Report them as agreement between two models, never as accuracy.
`ai_pilot_v1/` (one judge) is superseded by `ai_pilot_v2/`. The rows marked "not started" in the table below are the
human files of this folder and are still correct.

## Files

| File | Content | Status |
| --- | --- | --- |
| `facts.jsonl` | 70 facts: 10 pilot (dev), 60 main (test), stratified by `fact_type`; one fact covers all its events | done |
| `candidates.jsonl` | candidate units per fact, with the pools each came from and a shuffled `display_order` | P0, P1, P2, P3, P4, P6 (REFERENCES only) done; P2 missing for fact b541fa4b8ea60abd; P5 to do |
| `practice_facts.jsonl`, `practice_candidates.jsonl`, `annotation/annotate_practice.html` | 2 training facts outside the annotated set; never used in gold | done |
| `annotation/annotate_pilot.html`, `annotation/annotate_main.html` | single-file annotation tool, works offline in any browser | done |
| `annotation/judgments/*.jsonl` | exported by the tool, one file per annotator and phase | not started |
| `annotation/adjudication.jsonl` | adjudicator's decisions for `disagreements.jsonl` | not started |
| `agreement.json`, `disagreements.jsonl`, `gold.jsonl` | written by `tools/build_gold.py` | not started |
| `tools/select_facts.py` | deterministic fact selection (seed 20261221) | |
| `tools/build_pool.py` | pools P0, P1, P3, P4 (no LLM, no network) | |
| `tools/add_dense_pool.py` | pool P2 (Qwen/Qwen3-Embedding-8B) | |
| `tools/import_pool.py` | copy a pool computed elsewhere (e.g. P2 on a GPU machine) into candidates.jsonl | |
| `tools/chat_batches.py` | LLM pre-annotation through a chat window: export per-fact files, import answers | |
| `tools/add_graph_pool.py` | pool P6 (REFERENCES now; DEPENDS when an edges file with them exists) | |
| `tools/make_practice.py` | practice set and page | |
| `tools/build_annotation_tool.py` + `tools/annotation_template.html` | rebuild the tool after the pool changes | |
| `annotation/pilot_set.json` | the pilot set as plain JSON (`--json`): same facts, units, order and context as the HTML, items numbered `n`, no search index | |
| `tools/build_gold.py` | kappa, PSA, Krippendorff's alpha (bootstrap CI over facts), disagreements, gold per event | |

Run the tools from the kms-dataset root, in this order: `select_facts.py`, `build_pool.py` (rewrites candidates.jsonl with P0-P4 only), `add_dense_pool.py` (or `import_pool.py --pool P2_dense`), `add_graph_pool.py`, then `build_annotation_tool.py`. Unit ids and `content_hash` come from `data/processed/k8s/units.jsonl`.

## Pools

| Pool | Method | k |
| --- | --- | --- |
| P0_old_gold | units in the old `expected.json` of the fact's events (must_flag + related) | all |
| P1_bm25 | BM25 on leaf units; query = statement + new value + changed lines of the superseding trigger | 15 |
| P2_dense | Qwen/Qwen3-Embedding-8B on the same query (query instruction, see tools/add_dense_pool.py) | 15; done except fact b541fa4b8ea60abd |
| P3_entity | BM25 on the statement without the old value, only over units that do not contain the old value | 15 |
| P4_local_context | units within ±3 of an old-gold unit in the same section, and code blocks in that section | up to 15 |
| P5_llm_rerank | a model from a different family than the system under test | 15, to do |
| P6_graph | REFERENCES (+ DEPENDS later) linked to old-gold units, their ancestors or the edited page | 15 |
| P7_human_search | added by annotators during annotation | to do |

## Sampling weights

Main oversamples `behavior`, `default_value` and `limit_or_number` (all test facts of those types are taken).
`sampling_weight` = facts of that type in the split / facts selected; use it when reporting totals.

## Annotation workflow

1. Rebuild the tool after any pool change: `python kubernetes/eval/rq1_second_tier/tools/build_annotation_tool.py --phase pilot`.
2. Send `annotation/annotate_pilot.html` to each annotator. They enter their code (A1, A2), label, and press
   **Export judgments**. Answers also stay in their browser; **Import** restores them on another browser.
3. Put the exported files in `annotation/judgments/` and run `tools/build_gold.py`.
4. The adjudicator decides every line of `disagreements.jsonl` in `annotation/adjudication.jsonl`
   (`fact_id`, `unit_id`, `label`, `tier`, `dependency_kind`, `note`), then runs `tools/build_gold.py` again.
   Agreement in `agreement.json` is always computed before adjudication.

## LLM pre-annotation (decided 2026-12-21)

The pilot is annotated by two people. An LLM from another model family labels the same pilot
candidates with `tools/llm_annotate.py` (prompt `prompts/llm_annotator_v1.md`, the human guideline;
any OpenAI-compatible endpoint; key in `LLM_API_KEY`). `tools/compare_llm.py` compares it with the
people. If its kappa with each person is within 0.1 of the person-person kappa and it flags at least
90% of the units people labelled must_update, the main set is pre-annotated by the LLM: people
check every unit the LLM flags (must_update or should_review) and a random 20% of the rest.
Report this as "LLM pre-annotation, human-verified". LLM output lives in
`annotation/llm_judgments/` and never enters human agreement.

What was done instead for the pilot (2026-12-23): two AI judges from different model families labelled it
(`ai_pilot_v2/`), and the two people come afterwards. The acceptance rule above is unchanged and can only be
checked once A1 and A2 have finished.
