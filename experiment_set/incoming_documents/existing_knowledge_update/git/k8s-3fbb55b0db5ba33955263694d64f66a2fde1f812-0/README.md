# Incoming document `k8s-3fbb55b0db5ba33955263694d64f66a2fde1f812-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4af76d652233`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4af76d652233648e5e0b4f622e9207a16506436f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/leases.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-02-07 ("Improve Lease concept (#38307)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "heartbeats"  (`content/en/docs/concepts/architecture/nodes.md#heartbeats`)
     - section "heartbeats", block l3  (`content/en/docs/concepts/architecture/nodes.md#heartbeats#l3`)
   - `existing_knowledge_base/concepts/overview/working-with-objects/namespaces.md`
     - section "initial namespaces"  (`content/en/docs/concepts/overview/working-with-objects/namespaces.md#initial-namespaces`)
     - section "initial namespaces", block p3  (`content/en/docs/concepts/overview/working-with-objects/namespaces.md#initial-namespaces#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

