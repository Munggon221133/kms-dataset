# Incoming document `k8s-94c832e49f737eeccb212eb09a6a0508a6ce61ff-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `5c1e17252684`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5c1e17252684d35c21122a33a9400b690a837761`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/service.md` after a documentation change made on 2022-07-11 ("Batch fix links (3)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (8):
   - `existing_knowledge_base/concepts/scheduling-eviction/node-pressure-eviction.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/scheduling-eviction/taint-and-toleration.md`
   - `existing_knowledge_base/concepts/security/pod-security-standards.md`
   - `existing_knowledge_base/concepts/security/rbac-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/security/windows-security.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/storage/ephemeral-volumes.md`
   - `existing_knowledge_base/concepts/workloads/_index.md`
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`

Machine-readable version: `expected.json`.

