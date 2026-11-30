# Incoming document `k8s-0f26f17d3afb052bb5b947bb1db87d656df5d47f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6f25a21df0a3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6f25a21df0a3b11503c41a7997db3e4ef89553c6`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/kubectl/introduction.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-04-19 ("Improve kubectl introduction for clarity").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/kubectl/kubectl.md`
     - section "synopsis"  (`content/en/docs/reference/kubectl/kubectl.md#synopsis`)
     - section "synopsis", block p1  (`content/en/docs/reference/kubectl/kubectl.md#synopsis#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

