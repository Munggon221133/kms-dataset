# Incoming document `k8s-a9c9268c2065b598dc6738fc34030efe1dc8648d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `94c832e49f73`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 94c832e49f737eeccb212eb09a6a0508a6ce61ff`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/working-with-objects/object-management.md` after a documentation change made on 2022-07-11 ("Updated references in different pages with the correct titles").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/imperative-config.md`
     - section "whats next"  (`content/en/docs/tasks/manage-kubernetes-objects/imperative-config.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/manage-kubernetes-objects/imperative-config.md#whats-next#l1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/imperative-command.md`

Machine-readable version: `expected.json`.

