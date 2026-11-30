# Incoming document `k8s-2e4c7ca994cc7fa9cca8a02c7ea2bae0c2d9f57c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b2c4ef101628`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b2c4ef101628ab87a719eb4d1956810678800437`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/assign-pod-level-resources.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-02-13 ("fix typos in configure-pod-container").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
   - `existing_knowledge_base/tasks/configure-pod-container/assign-memory-resource.md`
   - `existing_knowledge_base/tasks/configure-pod-container/extended-resource.md`

Machine-readable version: `expected.json`.

