# Incoming document `k8s-145a3c022e03b49b267075750b2cbe6fc2737b66-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `60f6435dafd3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 60f6435dafd3e4be2b2167a82e4ab06d82b89dc2`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/declarative-validation.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-08-26 ("docs: add declarative validation tag reference documentation and link doc in appropriate places").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/reference/using-api/_index.md`
   - `existing_knowledge_base/reference/using-api/api-concepts.md`

Machine-readable version: `expected.json`.

