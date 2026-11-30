# Incoming document `k8s-18cf0d0e00affb7e6cc2409286d2a9a1031e734a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `2066d1456ee6`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2066d1456ee62ebfa355822ec023b8fd3d9032a9`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/cluster-management/install-use-dra.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-08-20 ("DRA driver install tutorial nits follow-on").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/_index.md`
     - section "cluster management"  (`content/en/docs/tutorials/_index.md#cluster-management`)
     - section "cluster management", block l1  (`content/en/docs/tutorials/_index.md#cluster-management#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

