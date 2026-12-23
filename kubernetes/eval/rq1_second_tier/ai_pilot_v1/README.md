# AI-assisted ground truth pilot v1 (10 DEV facts)

**Superseded by `../ai_pilot_v2/` (2026-12-23), which has both judges.** Kept as the record of the one-judge pilot.

AI labels here are provisional and are not gold. Start with `reports/AI_GROUND_TRUTH_PILOT_REPORT.md`; the rules are in `protocol.md`.

| Path | Content |
|---|---|
| `manifest.json`, `config.yaml` | commits, hashes, fact and event ids, settings |
| `inputs/` | DEV-only copy of the original 561 rows; DEPENDS and literal-match coverage |
| `facts.jsonl`, `candidates.jsonl` | the 10 facts; 866 candidates **with provenance (never show to a judge)** |
| `annotation/chat_batches/pilot/` | blinded judge input (10 batches + 8 in `extra_1/`) and Judge A's answers |
| `annotation/llm_judgments/` | imported judge files |
| `judgments/judge_a/` | validated Judge A labels |
| `consensus/` | reconciliation; `agreed_*` and `disagreements` stay empty until Judge B exists |
| `human_review/` | blinded page and instructions for A1 and A2 |
| `analysis/metrics.json`, `logs/` | metrics; audit of what the judges opened |

## Resume (from the kms-dataset root)

```
P=kubernetes/eval/rq1_second_tier/ai_pilot_v1
export PYTHONDONTWRITEBYTECODE=1
```

**Judge B by API** (paid; needs approval; resumes by itself):
```
export LLM_API_KEY=...        # never store it in the repository
python $P/tools/pilot.py tool llm_annotate --phase pilot --model <MODEL> --base-url <URL>
python $P/tools/analyze.py --judge-a pilot_chat_claude-opus-5-6.jsonl --judge-b pilot_<MODEL>.jsonl
```

**Judge B by chat:** paste each of the 18 batch files into a new chat. Save the answers under another folder first, because
`answers/` holds Judge A's: move `answers/` and `extra_1/answers/` to `answers_judge_a/`, create empty ones, save each
reply as `<batch name>.txt`, then
```
python $P/tools/pilot.py tool chat_batches import --phase pilot --model <MODEL>
python $P/tools/analyze.py --judge-a pilot_chat_claude-opus-5-6.jsonl --judge-b pilot_chat_<MODEL>.jsonl
```
Prefer the chat route for comparability: Judge A also saw one batch per fact, while the API route sends one unit per call.

**Humans:** put the exports of A1 and A2 in `annotation/judgments/`, then
```
python $P/tools/pilot.py tool build_gold          # agreement.json, disagreements.jsonl
python $P/tools/pilot.py tool compare_llm annotation/llm_judgments/pilot_chat_claude-opus-5-6.jsonl
python $P/tools/analyze.py --judge-a pilot_chat_claude-opus-5-6.jsonl
```
Adjudicate `disagreements.jsonl` in `annotation/adjudication.jsonl` and run `build_gold` again. It writes `gold.jsonl` in this
folder only; the official file is not touched.
