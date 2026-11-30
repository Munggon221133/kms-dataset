# Incoming document `k8s-3fbb55b0db5ba33955263694d64f66a2fde1f812-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4af76d652233`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4af76d652233648e5e0b4f622e9207a16506436f`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/leases.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-02-07 ("Improve Lease concept (#38307)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/architecture/nodes.md`
   - `existing_knowledge_base/concepts/overview/working-with-objects/namespaces.md`

Machine-readable version: `expected.json`.

