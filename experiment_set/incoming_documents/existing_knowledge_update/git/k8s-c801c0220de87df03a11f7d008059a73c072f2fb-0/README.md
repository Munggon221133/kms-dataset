# Incoming document `k8s-c801c0220de87df03a11f7d008059a73c072f2fb-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0af0de04f260`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0af0de04f260b2d8d6f864759e07386f2df46834`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volumes.md` after a documentation change made on 2022-11-01 ("Fix links about flexvolume").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/storage/windows-storage.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "persistent storage"  (`content/en/docs/concepts/storage/windows-storage.md#persistent-storage`)
     - section "persistent storage", block l7  (`content/en/docs/concepts/storage/windows-storage.md#persistent-storage#l7`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

