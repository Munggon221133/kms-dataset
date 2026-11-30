# Incoming document `k8s-d506ce027f01f54b76de2c2abafb44a3d5c3da90-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0a218ec12cac`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0a218ec12cac67baa3e84d9688d9e12ed3143d35`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/kubernetes-api.md` after a documentation change made on 2025-01-08 ("Fix feature gate name conflicts (2/2)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tutorials/security/apparmor.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

