# Incoming document `k8s-24ee2527d0ddc9c91782b9487bf5904e470f1287-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `14671be57988`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 14671be579887098c7ec0cb83ba3d4fd330965c0`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/networking.md` after a documentation change made on 2022-01-05 ("migrate the K8s networking model section (#28617)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/services-networking/_index.md`
     - section "intro"  (`content/en/docs/concepts/services-networking/_index.md#_intro`)
     - section "intro", block l2  (`content/en/docs/concepts/services-networking/_index.md#_intro#l2`)
     - section ""  (`content/en/docs/concepts/services-networking/_index.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

