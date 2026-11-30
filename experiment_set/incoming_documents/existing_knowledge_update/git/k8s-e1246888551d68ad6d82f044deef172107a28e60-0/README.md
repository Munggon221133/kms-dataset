# Incoming document `k8s-e1246888551d68ad6d82f044deef172107a28e60-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e4a2ab2bd03b`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e4a2ab2bd03b54156ff2bc66e558ca5c8d033c9b`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md` after a documentation change made on 2023-10-17 ("Clearer information about the emptyDir and correction for how topologyKey works (#42780)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/storage/volumes.md`

Machine-readable version: `expected.json`.

