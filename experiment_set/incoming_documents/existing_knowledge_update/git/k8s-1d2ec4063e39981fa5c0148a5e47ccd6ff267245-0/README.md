# Incoming document `k8s-1d2ec4063e39981fa5c0148a5e47ccd6ff267245-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `70b445f2b8cf`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 70b445f2b8cf0973ec22239a096bc066002d582a`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/_index.md` after a documentation change made on 2023-09-19 ("Add generated references for metric APIs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/external-api/_index.md`

Machine-readable version: `expected.json`.

