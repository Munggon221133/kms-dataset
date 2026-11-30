# Incoming document `k8s-b317d783ffe3146296c2d6e74f7a26d804f8324a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ff203b0774f3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ff203b0774f3f4c0f41a3d4db6986c5e0ef01e7e`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volumes.md` after a documentation change made on 2022-11-07 ("Clarify emptyDir sizeLimit").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/configuration/manage-resources-containers.md`
     - section "local ephemeral storage > setting requests and limits for local ephemeral storage"  (`content/en/docs/concepts/configuration/manage-resources-containers.md#local-ephemeral-storage/setting-requests-and-limits-for-local-ephemeral-storage`)
     - section "local ephemeral storage > setting requests and limits for local ephemeral storage", block p6  (`content/en/docs/concepts/configuration/manage-resources-containers.md#local-ephemeral-storage/setting-requests-and-limits-for-local-ephemeral-storage#p6`)
     - section "local ephemeral storage > setting requests and limits for local ephemeral storage", block c7  (`content/en/docs/concepts/configuration/manage-resources-containers.md#local-ephemeral-storage/setting-requests-and-limits-for-local-ephemeral-storage#c7`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

