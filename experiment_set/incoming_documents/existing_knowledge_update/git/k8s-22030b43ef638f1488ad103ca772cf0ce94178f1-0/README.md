# Incoming document `k8s-22030b43ef638f1488ad103ca772cf0ce94178f1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `897d0df998c8`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 897d0df998c85101d7c653fea964675ad395f06a`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/pull-image-private-registry.md` after a documentation change made on 2024-11-20 ("Clarify image pull secret documentation (#48718)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/containers/images.md`
     - section "using a private registry"  (`content/en/docs/concepts/containers/images.md#using-a-private-registry`)
     - section "using a private registry", block l2  (`content/en/docs/concepts/containers/images.md#using-a-private-registry#l2`)

Machine-readable version: `expected.json`.

