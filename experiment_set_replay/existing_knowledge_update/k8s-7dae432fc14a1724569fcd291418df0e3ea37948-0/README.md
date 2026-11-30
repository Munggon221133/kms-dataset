# Incoming document `k8s-7dae432fc14a1724569fcd291418df0e3ea37948-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `55ba2a5f09e9`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 55ba2a5f09e99684e8df444560dbda00c062878c`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/observability.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-09-21 ("Document Metrics API in observability concepts").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/extend-kubernetes/_index.md`

Machine-readable version: `expected.json`.

