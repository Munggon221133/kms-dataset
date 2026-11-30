# Phase 7.2 target facts

Generator: Claude Sonnet sub-agents in Claude Code (no API key available; researcher's choice on
2026-11-30). Prompt `prompts/fact_confirm_v1.md`, the same text as the API route. Inputs and raw answers:
`data/interim/llm_agent/7.2/full/` (12 chunks of 40 candidates). Converted answers:
`data/interim/llm/7.2_confirm_agent_full.results.jsonl`.

| Step | Count |
| --- | --- |
| Candidates from 7.1 | 471 |
| Answered, valid against the schema | 471 (0 missing, 0 schema errors) |
| Judged not a changeable fact | 300 |
| Changeable fact, but fewer than 3 documents left after removing unrelated sentences | 116 |
| **Confirmed target facts (>= 3 documents)** | **55** (written to `data/interim/target_facts.jsonl`) |

Documents per changeable fact after the LLM removed unrelated sentences:

| documents | 1 | 2 | 3 | 4 | 5+ |
| --- | --- | --- | --- | --- | --- |
| facts | 29 | 87 | 43 | 6 | 6 |

So a 2-document minimum would give 142 facts; the plan's 3-document minimum gives 55.

Fact types (55): name_or_identifier 30, behavior 8, version 6, default_value 5,
api_group_or_version 3, other 3.

## Issues

- **Far below the 300 target.** With 3 triggers per fact, 55 facts give 165 synthetic events.
- **Near-duplicates.** Different surface strings can give the same fact. For example,
  `--system-reserved` and `--kube-reserved` are separate candidates for one statement. These should be
  merged before 7.3, or one fact's documents would leak into another's split.
- **Contributor-process facts.** Some facts are about the docs project rather than Kubernetes (Slack
  channel `#sig-docs`, the reference-docs repository path). They are valid facts but less typical
  of organisational knowledge.
- **Uneven acceptance rate by chunk** (5–33 of 40). Candidates are sorted by text, so chunk 01 is mostly
  flags, which are more often real facts. This reflects the content, not inconsistent agents. It was
  not checked further.

Sub-agent tokens for 7.2: about 1.1M including the pilot.
