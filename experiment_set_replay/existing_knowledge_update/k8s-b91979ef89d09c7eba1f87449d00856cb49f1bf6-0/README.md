# Incoming document `k8s-b91979ef89d09c7eba1f87449d00856cb49f1bf6-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `cafc3455a0cd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cafc3455a0cd7e82e69c5e30f6918ddc82909c60`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/access-application-cluster/access-cluster.md` after a documentation change made on 2022-03-25 ("Remove duplicated contents for accessing the API server").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/run-application/access-api-from-pod.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

