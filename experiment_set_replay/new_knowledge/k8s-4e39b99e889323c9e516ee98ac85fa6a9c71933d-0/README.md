# Incoming document `k8s-4e39b99e889323c9e516ee98ac85fa6a9c71933d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `62aeaa6d8479`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 62aeaa6d84795b89b8e440b46a4fd62be43d65dd`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/stateless-application/canary-deployment.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-09-16 ("Add tutorial for deploying a Canary Release and related examples").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (5):
   - `existing_knowledge_base/concepts/services-networking/service.md`
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - `existing_knowledge_base/concepts/workloads/management.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/stateless-application/expose-external-ip-address.md`
   - `existing_knowledge_base/tutorials/stateless-application/guestbook.md`

Machine-readable version: `expected.json`.

