# Incoming document `k8s-46aae33827d14da2824a16be8536fbe36abaf60f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `13d6951db62d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 13d6951db62d532b077f8230e9e8d40349a40a6e`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/run-application/delete-stateful-set.md` after a documentation change made on 2022-07-22 ("update docs labels").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (7):
   - `existing_knowledge_base/concepts/configuration/overview.md`
   - `existing_knowledge_base/concepts/services-networking/dual-stack.md`
   - `existing_knowledge_base/concepts/services-networking/service-traffic-policy.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/services-networking/service.md`
   - `existing_knowledge_base/concepts/workloads/pods/init-containers.md`
   - `existing_knowledge_base/tasks/debug/debug-application/debug-statefulset.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/network/validate-dual-stack.md`

Machine-readable version: `expected.json`.

