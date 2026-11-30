# Incoming document `k8s-c2555da01096b8ba182ea349360f0bb88b835221-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f6b90c17f74f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f6b90c17f74f09b6699af6f23c9b4ac33c5b57c5`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/persistent-volumes.md` after a documentation change made on 2022-11-06 ("Deprecate glusterfs in more places").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/storage/storage-classes.md`
     - section "parameters > glusterfs"  (`content/en/docs/concepts/storage/storage-classes.md#parameters/glusterfs`)
     - section "parameters"  (`content/en/docs/concepts/storage/storage-classes.md#parameters`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/storage/volumes.md`

Machine-readable version: `expected.json`.

