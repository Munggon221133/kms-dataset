# Incoming document `k8s-07d187a94747d031e63d225ce162e358478229a2-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `3cfecaaff08e`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3cfecaaff08ee602126dd45faff352210580c15c`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/nodes.md` after a documentation change made on 2023-08-19 ("Clean up mixed-version-proxy.md and nodes.md").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/architecture/mixed-version-proxy.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

