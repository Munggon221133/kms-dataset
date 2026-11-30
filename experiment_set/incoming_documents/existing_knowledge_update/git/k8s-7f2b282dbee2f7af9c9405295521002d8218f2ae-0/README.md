# Incoming document `k8s-7f2b282dbee2f7af9c9405295521002d8218f2ae-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4556399e992c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4556399e992c03e0d0f05b63cd0634c5ba1d4d87`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/manage-resources-containers.md` after a documentation change made on 2021-04-03 ("Add reference doc for kube-scheduler policy").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section ""  (`content/en/docs/reference/_index.md`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/reference/scheduling/policies.md`

Machine-readable version: `expected.json`.

