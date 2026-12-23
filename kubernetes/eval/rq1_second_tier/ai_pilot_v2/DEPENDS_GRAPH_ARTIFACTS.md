# DEPENDS graph files

**Update, 2026-12-23 (later the same day).** The files listed as missing below are present on the macOS machine, in
`agentic-knowledge-management/output/exp-impact-01-g4pilotA/`, and their SHA-256 values match the table: `pilot_graph/edges_depends_within.jsonl`
(88 lines), `edges_depends_cross.jsonl` (55 lines), `pilot_pages.txt` (16 lines). They have not been copied to `internal/graph_inputs/g4pilotA/`
and `extend` has not been run, so there is still no round 2. The two open checks below (unit IDs, which judge model made the edges) are still
open. The full G3 run on 419 pages is still in progress (14,480 within-page judgements written so far); G4 on the full knowledge base has not finished.

**Update, 2026-12-23 (evening).** The three files were copied to `internal/graph_inputs/g4pilotA/` (hashes match) and `extend` was run:
143 DEPENDS edges read (88 within a page, 55 across pages), **no new candidate for any of the 10 facts, so no round 2 was created.** Reason: none
of the 15 pilot pages is a page that states one of the 10 facts, so no stating section has a DEPENDS edge. This says nothing about how useful
DEPENDS is. Round 2 waits for the full G3 / G4 run on 419 pages. Which judge model made these edges is still not confirmed.

The text below is the earlier note, kept as the record.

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
