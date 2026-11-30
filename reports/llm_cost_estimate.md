# LLM cost estimate for Phase 7.2–7.4 (stop point after 7.1)

Prepared 2026-11-30, before any LLM call. Prices are Anthropic first-party list prices as cached
in the Claude API reference on 2026-11-03 (per million tokens, input / output). Batch API is 50% of
these. Token sizes come from this dataset: 471 candidates in `data/interim/fact_candidates.jsonl`,
175 mention tokens per candidate on average, documents median 1,304 and mean 2,162 tokens. Call
counts and output lengths are my estimates and could be off by about 1.5×.

## Calls and tokens (if 300 facts survive 7.2)

| Step | What one call does | Calls | Input tokens / call | Output tokens / call (incl. thinking) | Input total | Output total |
| --- | --- | --- | --- | --- | --- | --- |
| 7.2 confirm facts | read all mentions of one candidate; same fact? write it as one sentence with current value | 471 | ~700 | ~700 | 0.33M | 0.33M |
| 7.3 generate triggers | write one document (additive / superseding / conflicting) from the fact + 2 real example docs; superseding also gets the source doc to edit | 900 | ~5,200 | ~3,300 | 4.7M | 3.0M |
| 7.4 blind check | classify the trigger against one old unit without seeing the label | 900 | ~2,300 | ~400 | 2.1M | 0.36M |
| **Total** | | **2,271** | | | **7.1M** | **3.7M** |

If 7.2 keeps fewer facts (likely: many candidates are generic terms such as `Node`, `POST`, `type`,
or version numbers shared by unrelated facts), 7.3 and 7.4 shrink in proportion. With 150 facts,
the total is about 3.7M input / 2.0M output.

## Cost by model (300 facts, with a 1.3× margin for retries and failed checks)

| Model | Input / Output $ per M | Standard | Batch API (50%) |
| --- | --- | --- | --- |
| Claude Haiku 5.5 | 0.10 / 0.50 | ~$3 | ~$2 |
| Claude Sonnet 5.5 | 2 / 10 | ~$67 | ~$33 |
| Claude Opus 5.5 | 4 / 20 | ~$133 | ~$67 |
| Claude Fable 5.2 | 8 / 40 | ~$266 | ~$133 |

7.3 is about 80% of the cost. 7.2 alone costs under $10 on any of these models.

## Decisions needed before 7.2

1. **Budget approval.** Approve a ceiling. The run stops if spend reaches it.
2. **Generator model (7.2–7.3).** The plan requires that it is **not** the model the system under
   test will use. Which model will the Agentic KMS system use?
3. **Checker model (7.4).** Preferably a different model from the generator, so a model is not
   grading its own output.
4. **Batch API or not.** Batch halves the cost, and results can take up to 24 hours. The pipeline is
   offline, so batch fits.

## Practical notes

- The API key is read only from the environment variable. It is never written to config, logs or files.
- Every record stores model, prompt version and seed. Prompts are committed under `prompts/`.
- Fact candidates contain only Kubernetes documentation text (CC BY 4.0). No customer data is sent.
