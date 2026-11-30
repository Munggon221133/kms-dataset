# Incoming document `k8s-4cf394bb1ab1d25b233d237fbcd1e06418032327-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `5ca25c1e713f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5ca25c1e713f81d1dbfe9a907c7b3215a702370b`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/style/hugo-shortcodes/index.md` after a documentation change made on 2024-10-22 ("Redo cluster diagram details on architecture page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/architecture/_index.md`
     - section "intro"  (`content/en/docs/concepts/architecture/_index.md#_intro`)
     - section "intro", block p4  (`content/en/docs/concepts/architecture/_index.md#_intro#p4`)
     - section "control plane components > cloud controller manager"  (`content/en/docs/concepts/architecture/_index.md#control-plane-components/cloud-controller-manager`)
     - section "intro"  (`content/en/docs/concepts/architecture/_index.md#_intro`)
     - section "control plane components > cloud controller manager"  (`content/en/docs/concepts/architecture/_index.md#control-plane-components/cloud-controller-manager`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

