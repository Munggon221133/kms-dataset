# Incoming document `k8s-b6faf1c86352b90bfb59f1fa7f64c5193229c0cd-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e2cda2eec3bd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e2cda2eec3bd0f7780dccb5c558bc23ef9266336`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/projected-volumes.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-07-16 ("[en] fix typos in /projected-volumes.md").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
     - section "specifying a structural schema > field pruning"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning`)
     - section "specifying a structural schema > field pruning", block p11  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning#p11`)
     - section "specifying a structural schema > field pruning", block c12  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning#c12`)
     - section "validation rules"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules`)
     - section "validation rules", block t20  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules#t20`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

