# Incoming document `k8s-e777fc24260c3dac3240c052e4dfa47571b3efd3-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d2ebf0fde645`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d2ebf0fde645795f9d81c7924e66e0b9030cd022`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/dynamic-resource-allocation.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-02-19 ("Fix some links in the English docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (8):
   - `existing_knowledge_base/concepts/cluster-administration/dra.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/containers/container-lifecycle-hooks.md`
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md`
   - `existing_knowledge_base/concepts/security/hardening-guide/scheduler.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/storage/projected-volumes.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/reference/_index.md`
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
   - `existing_knowledge_base/tasks/configure-pod-container/static-pod.md`

Machine-readable version: `expected.json`.

