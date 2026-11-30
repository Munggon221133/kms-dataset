# Incoming document `k8s-593a5d3747c00ab3dcc816c5452bd471a0cbd916-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6ee58cd67b9f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6ee58cd67b9f57e3ab477fc2ee5a11ec708b5e22`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/kubectl/cheatsheet.md` after a documentation change made on 2022-05-31 ("Fix typos in tasks docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/tasks/debug/debug-cluster/local-debugging.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`

Machine-readable version: `expected.json`.

