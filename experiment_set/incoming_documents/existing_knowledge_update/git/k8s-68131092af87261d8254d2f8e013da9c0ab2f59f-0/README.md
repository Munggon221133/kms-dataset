# Incoming document `k8s-68131092af87261d8254d2f8e013da9c0ab2f59f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e7a7fab18d04`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e7a7fab18d049647b9bebd9836870bd2d76d4f3e`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/endpoint-slices.md` after a documentation change made on 2025-11-07 ("Improve glossary entries for EndpointSlice and Endpoints").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "container probes > types of probe"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-probes/types-of-probe`)
     - section "container probes > types of probe", block p3  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-probes/types-of-probe#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

