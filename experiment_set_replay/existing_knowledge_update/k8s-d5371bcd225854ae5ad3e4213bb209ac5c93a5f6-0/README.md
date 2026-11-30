# Incoming document `k8s-d5371bcd225854ae5ad3e4213bb209ac5c93a5f6-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `7354de6d5f04`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 7354de6d5f04a0433bddcb97bea9149d05bbe712`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/run-application/configure-pdb.md` after a documentation change made on 2023-03-15 ("Tweak line wrappings in run-application").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/tasks/run-application/delete-stateful-set.md`
   - `existing_knowledge_base/tasks/run-application/scale-stateful-set.md`

Machine-readable version: `expected.json`.

