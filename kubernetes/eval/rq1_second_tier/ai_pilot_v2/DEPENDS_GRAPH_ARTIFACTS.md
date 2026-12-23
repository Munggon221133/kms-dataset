# DEPENDS graph files

2026-12-23. **The edge files of the 22 December 15-page run are not on this machine.** Searched: both project folders including ignored output folders, and every
local and remote Git branch, by file name. Other projects on this computer were not searched.

## What is missing

The run's own metadata (`origin/pilot-eval`, run settings only; scores were not opened) names the files and their hashes. Paths are relative to the
`agentic-knowledge-management` folder on the machine that ran it:

| File | SHA-256 |
|---|---|
| `output/exp-impact-01-g4pilotA/pilot_graph/edges_depends_within.jsonl` | `db10246d9bbfd150e3ea1c39a6f6847b2db1653ada85eb44efa5ba968257b6d5` |
| `output/exp-impact-01-g4pilotA/edges_depends_cross.jsonl` | `747df7f23b7c2da65d6c63bf34d170432b3d1919e231fd8270be70c8d5247bfb` |
| `output/exp-impact-01-g4pilotA/pilot_pages*.txt` (page list) | not recorded |

Copy all three to `ai_pilot_v2/internal/graph_inputs/g4pilotA/`. Do not copy `pilot_events.jsonl` or any scores.

## What is known

| Check | Result |
|---|---|
| Dataset | Commit `63ed108`; the knowledge base and unit files are unchanged since, so unit IDs should match. Confirm on arrival |
| Configuration | `config/exp_impact_g4pilotA.yaml`: grouped mode, prompt `depends_counterfactual`, temperature 0 |
| Judge model | `deep10/Qwen3.8-Flash-Next` in the run metadata; the YAML names `qwen3.8:27b-q4_K_M`. **Confirm which one made the edges** |
| Within-page and cross-document coverage, coverage of the 10 pilot facts | Unknown without the files |

The only DEPENDS file available, the partial G3 snapshot of 21 December (271 within-page edges, no cross-document edges), was tested with `extend` in a scratch copy.
It adds **no** candidate for any of the 10 facts, so no extension round was created. This says nothing about how useful DEPENDS is: the snapshot covers
only 2 of the 22 pages that state a pilot fact.

## When the files arrive

```
cd kms-dataset
certutil -hashfile <file> SHA256
python kubernetes/eval/rq1_second_tier/ai_pilot_v2/tools/v2.py extend --edges <within file> <cross file> --name g4pilotA
```

This makes a separate blinded round 2: the new DEPENDS neighbours plus as many random units. Round 1 does not change.
