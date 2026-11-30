# Incoming document `k8s-714e0533affaf23dcbc0be5a73f5ce77b03298b0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e38e9cb28d5f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e38e9cb28d5fd2d72ce8837c4d0b3312148b2122`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md` after a documentation change made on 2024-06-07 ("Modify registry.k8s.io/nginx-slim version from 0.8 to 0.24").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "components"  (`content/en/docs/concepts/workloads/controllers/statefulset.md#components`)
     - section "components", block c2  (`content/en/docs/concepts/workloads/controllers/statefulset.md#components#c2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

