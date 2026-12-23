# Preflight report

2026-12-23, before any V2 judgment. All checks pass. Hashes: `internal/manifest.json`; machine-readable result: `internal/preflight.json`.

## Corrections made first

The first freeze (04:43 UTC) was replaced. No judgment existed. Its files are in `internal/superseded_freeze_1/`. The scenarios, the 1,479 candidates, the
lexicon and the V1 mapping are byte-identical in both freezes.

| Problem | Correction |
|---|---|
| The mixed-role rule did not cover a valid statement next to a use that becomes wrong | The tier follows the part that becomes wrong; one invented example added |
| The shared rubric said "Most units are not_affected", an expected label distribution | Removed for every judge and person; the human instructions had a similar sentence |
| Human pages held all 16 scenarios | They hold the 10 primary scenarios, 941 units |
| An answer file saved under another batch's name could be mapped to the wrong units | Every answer line carries its batch name; the import rejects a mismatch |
| The page accepted an import from another annotator | It refuses a file with another annotator code or from another page |
| `gold` could pass on an agreed mixed unit without adjudication | Such units stay out of the human reference, and the output is named `gold_provisional.jsonl` until all are adjudicated |
| Analysis had a pooled "all scenarios" result | Removed; human labels for a secondary scenario are refused |

## Checks (`tools/check_packages.py`)

| Check | Result |
|---|---|
| Frozen protocol, guideline, prompt, manifest, sources and V1 files match their hashes | 21 files |
| Every event is DEV in `facts.jsonl`, `index.jsonl` and `splits.json` | 37 events, 10 facts |
| Each scenario has the value in its own events' `expected.json`, document and evidence | 16 of 16 |
| Scenario-unit pairs are unique and unit texts unchanged | 1,479 |
| Judge A and Judge B batches are byte-identical | 47 |
| Judges and people get the same rules, statement, values, evidence, order, text and context | 941 shared units |
| No source, rank, edge, label, V1 answer text, hypothesis, event type or TEST fact in a package | 101 files |

## Tests on fabricated answers, in a scratch copy

- **Judge import:** 1,479 of 1,479 answers map to their stable IDs. Broken lines, a swapped batch file, a Claude or Qwen Judge B and V1 answers are rejected;
  a retry adds only the missing unit.
- **Human page** (`tools/test_human_page.mjs`, headless Chromium): save, export, close and reopen, import into an empty browser with exact restoration,
  resume at the first open unit, final export of all 941 units plus one searched unit, refusal of another annotator's file.
- **After the export:** agreement, adjudication, per-event labels and analysis run; a new graph round leaves round 1 byte-identical.

The tested pages, candidates, batches and `v2.py` are byte-identical to the frozen ones. Not tested: Firefox, Safari, and a real ChatGPT reply.
