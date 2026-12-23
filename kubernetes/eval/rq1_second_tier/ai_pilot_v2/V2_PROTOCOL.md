# Annotation protocol, pilot V2

Prompt version `llm_annotator_v2.1`. Frozen before any V2 judgment; hashes are in `internal/manifest.json`. A later change needs a new version.
A first freeze (04:43 UTC on 2026-12-23) was replaced before any judgment existed; what changed is in `PREFLIGHT_REPORT.md`, and its files are in
`internal/superseded_freeze_1/`. The scenarios, candidates and lexicon are byte-identical in both.
Scope: the 10 DEV pilot facts only. V1 (`../ai_pilot_v1/`) is kept unchanged.

## What changed from V1

| Topic | V1 | V2 |
|---|---|---|
| Unit of annotation | fact x unit | **scenario** x unit; a scenario is one fact with one new value |
| New value | the conflicting event's value for every event | each event keeps the value its document states |
| Evidence shown | superseding diff, sometimes with another value; nothing for one fact | text of the incoming document with the scenario's own value, for every scenario |
| T1 / T2 | "states the fact" / "depends on it" | role of the unit (`T1_T2_DECISION_GUIDELINES.md`) |
| Extra fields | - | `mixed_roles` from the annotator; `has_indirect_impact`, `requires_adjudication`, `T2_explicit` / `T2_implicit` computed by code |
| Lexical coverage | case-insensitive substring, 15 per fact | whole-identifier match with listed aliases, no cap |
| Batches | one per fact, up to 103 units | at most 40 units and about 60,000 characters |

Unchanged: the four labels, the substitution test, one inference step, the dependency kinds, the evidence rule and 600 characters of context.

## Scenarios

- `<fact>-s1`: the value of the superseding events. **Primary**, 10 scenarios. For four facts the conflicting event has the same
  value (or does not exist), so `s1` covers it too.
- `<fact>-s2`: the conflicting event's value where it differs. **Secondary**, 6 scenarios.
- Additive events change nothing. They need no judgment: must_update and should_review are empty by rule.
- A judgment belongs to its scenario. It is never copied to the other scenario of the fact, even for the same unit.
- Primary and secondary results are always reported separately and never pooled. Intervals resample facts, not scenarios.
- **Who judges what:** both AI judges judge all 16 scenarios (1,479 units each). A1 and A2 judge the 10 primary scenarios (941 units each).
  Secondary labels are therefore AI-only and are never called human-validated.

## Event mapping (`tools/v2.py gold`, which runs the repository's `build_gold.py`)

Superseding: labels of its scenario, without units of the page the event replaces. Conflicting: labels of its scenario, read as
"these units now disagree with the new page". Additive: empty. Output stays in `internal/human/` and is never the official gold.

## Blinding

Packages hold the scenario, the incoming text and the units in seeded random order. They hold no pool, rank, score, edge, existing
label, other answer or result, and no name of the event type. `packages/` is separate from `internal/`; send only a package.

## Status and agreement

- Mixed-role units count once, as T1. Each needs adjudication; until then it is not part of the human reference.

- `llm_single`, `llm_consensus`, `llm_disagreement`; `human_verified` and `adjudicated` only for real human work.
- V1 and V2 judgments are never combined. The rubric and the inputs differ.
- A valid answer is never regenerated because of its label. Only missing or malformed lines are asked again.
- Acceptance: AI-human kappa within 0.1 of human-human kappa with each person; the AI flags at least 90% of human must_update units. T2,
  T2_explicit and T2_implicit recall are reported on their own; under 10 human-confirmed units means inconclusive.

## Candidate pool

All 866 V1 candidates, plus every unit that passes the lexical rule in `CANDIDATE_COVERAGE_AUDIT.md`. Both scenarios of a fact use
the same units. Later graph candidates form a new round (`tools/v2.py extend`) and never change round 1.
