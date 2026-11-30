# Incoming document `k8s-9028af1ae32ebf62c5384cc7fd7f7bc7ba624fb0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `1afb8768f40d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 1afb8768f40de6ae7548149d38008e7e212af15c`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/containers/images.md` after a documentation change made on 2021-11-17 ("Add docs about auth differences between Docker and Kubernetes").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/configure-pod-container/pull-image-private-registry.md`

Machine-readable version: `expected.json`.

