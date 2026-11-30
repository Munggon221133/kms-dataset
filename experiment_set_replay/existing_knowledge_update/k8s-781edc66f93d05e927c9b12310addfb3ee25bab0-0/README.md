# Incoming document `k8s-781edc66f93d05e927c9b12310addfb3ee25bab0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c051e11e84b8`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c051e11e84b833864d5d919ba1b9ec88c67d3fd5`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/extend-kubernetes/_index.md` after a documentation change made on 2022-09-23 ("Update “Extend Kubernetes” concept overview").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
   - `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/_index.md`

Machine-readable version: `expected.json`.

