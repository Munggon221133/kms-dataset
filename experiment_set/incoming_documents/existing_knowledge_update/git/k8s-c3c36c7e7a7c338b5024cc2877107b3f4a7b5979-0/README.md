# Incoming document `k8s-c3c36c7e7a7c338b5024cc2877107b3f4a7b5979-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `be8e1a5371e3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha be8e1a5371e39cf03e8d10558c6433368e5fb3cc`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/topology-spread-constraints.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-03-26 ("Update API version from `kubescheduler.config.k8s.io/v1beta3` to `kubescheduler.config.k8s.io/v1`").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
     - section "affinity and anti affinity > node affinity > node affinity per scheduling profile"  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile`)
     - section "affinity and anti affinity > node affinity > node affinity per scheduling profile", block c3  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile#c3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

