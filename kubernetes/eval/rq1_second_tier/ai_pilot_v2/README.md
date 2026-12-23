# Pilot V2 (10 DEV facts, 16 scenarios)

Status and open points: `V2_READINESS_REPORT.md`. Rules: `V2_PROTOCOL.md` and `T1_T2_DECISION_GUIDELINES.md`.

**Now (2026-12-23):** both AI judges are complete (Judge A `claude-opus-5-6`, Judge B `gpt-6.3-astra` through Codex CLI). A1 and A2 have not
started; human annotation is deferred until after the first results presentation (2026-12-24), as agreed with the research advisor. The
DEPENDS round has not been run.

| Path | Who may see it |
|---|---|
| `judge_b_blind_export/` | Judge B: upload one file from `batches/` per new chat |
| `packages/annotator_A1`, `annotator_A2` | send **only the one folder** the annotator needs |
| `packages/judge_a/` | Judge A batches, identical to Judge B's |
| `answers/<judge>/` | raw replies, `batch_NNN.jsonl` |
| `proposed_exporter/` | proposed fix for the fact export, not applied |
| `internal/` | research team only: provenance, mappings, audits, imported labels, analysis |

Run from the kms-dataset root (Python 3.11+, no packages needed):

```
V=kubernetes/eval/rq1_second_tier/ai_pilot_v2/tools
python $V/check_packages.py                                          # before sending anything
python $V/v2.py import --judge judge_b --model gpt-6.3-astra         # repeat until 0 problems; valid answers are kept
python $V/v2.py import --judge judge_a --model claude-opus-5-6
python $V/v2.py analyze                                              # internal/analysis/metrics.json
```

**Humans.** Put the exports in `internal/human/judgments/`, then run `v2.py gold`. It writes agreement (before adjudication) and
`internal/human/to_adjudicate.jsonl`: every disagreement and every mixed-role unit. Write the decisions to `internal/human/adjudication.jsonl`,
one line per unit (`fact_id`, `unit_id`, `label`, `tier`, `dependency_kind`, `note`), and run `gold` and `analyze` again. Until every
listed unit is decided the result is `gold_provisional.jsonl`. The final `gold.jsonl` is a pilot file, not the official gold.

**When more DEPENDS edges exist.** Copy the finished edge files from the graph machine, then:

```
python $V/v2.py extend --edges edges_depends_within.jsonl edges_depends_cross.jsonl --name g3g4-full
```

This creates round 2 with only new units: DEPENDS neighbours of the stating sections, up to 15 per fact, plus as many random units, so a
batch does not reveal a method. Round 1 is not touched. Packages appear in `round_2/` folders; the import and analysis read all rounds.

**Judge B through Codex CLI** instead of the chat window. Needs a ChatGPT login (`codex login`); an API key is never used. Raw replies, logs and the
frozen configuration are in `internal/judge_b_codex/`, final answers in `answers/judge_b/`. Do not mix with replies from another model.

```
python $V/run_codex_judge_b.py --preflight    # offline isolation test
python $V/run_codex_judge_b.py --resume       # every missing batch, one at a time; stops at 90% of a usage window
python $V/run_codex_judge_b.py --status
```
