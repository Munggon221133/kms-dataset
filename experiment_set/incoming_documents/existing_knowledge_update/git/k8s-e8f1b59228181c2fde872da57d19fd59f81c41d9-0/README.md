# Incoming document `k8s-e8f1b59228181c2fde872da57d19fd59f81c41d9-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f1af6cfa4d70`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f1af6cfa4d708a6b604802a3cf4ac4683edc098e`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md` after a documentation change made on 2026-01-26 ("docs: Add Pod resize documentation to concept and task pages").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (7):
   - `existing_knowledge_base/concepts/configuration/manage-resources-containers.md`
   - `existing_knowledge_base/concepts/workloads/pods/pod-qos.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md`
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md`
   - `existing_knowledge_base/tasks/configure-pod-container/assign-pod-level-resources.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/configure-pod-container/quality-service-pod.md`

Machine-readable version: `expected.json`.

