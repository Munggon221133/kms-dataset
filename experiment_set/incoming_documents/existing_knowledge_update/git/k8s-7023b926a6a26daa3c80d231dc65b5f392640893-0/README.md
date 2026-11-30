# Incoming document `k8s-7023b926a6a26daa3c80d231dc65b5f392640893-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f89e0ba1c958`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f89e0ba1c9584dcf7abcacf004e7eaa762b28997`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/pull-image-private-registry.md` after a documentation change made on 2022-01-24 ("[en] Updated the page to be more docker specific (#31421)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configure-pod-container/assign-memory-resource.md`
     - section "exceed a containers memory limit"  (`content/en/docs/tasks/configure-pod-container/assign-memory-resource.md#exceed-a-containers-memory-limit`)
     - section "exceed a containers memory limit", block c14  (`content/en/docs/tasks/configure-pod-container/assign-memory-resource.md#exceed-a-containers-memory-limit#c14`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

