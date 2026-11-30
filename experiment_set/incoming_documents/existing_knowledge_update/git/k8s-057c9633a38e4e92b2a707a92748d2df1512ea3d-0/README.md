# Incoming document `k8s-057c9633a38e4e92b2a707a92748d2df1512ea3d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `12a8768dbd22`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 12a8768dbd227436462b5968bc34078e2f1e6866`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/access-cluster-api.md` after a documentation change made on 2023-12-22 ("Clean up change-default-storage-class and access-cluster-api tasks").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`
     - section "changing the default storageclass"  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass`)
     - section "changing the default storageclass", block l1  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

