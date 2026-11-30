# Incoming document `k8s-18b5b1fb93627e4005447620a5ac04119f759774-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `cfb4d2ab9384`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cfb4d2ab9384fb83349e6b199838578253ce914e`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/pod-topology-spread-constraints.md` after a documentation change made on 2022-03-05 ("Update scheduler configuration sample version").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
     - section "affinity and anti affinity > node affinity > node affinity per scheduling profile"  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile`)
     - section "affinity and anti affinity > node affinity > node affinity per scheduling profile", block c3  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile#c3`)
   - `existing_knowledge_base/concepts/scheduling-eviction/resource-bin-packing.md`
     - section "enabling bin packing using requestedtocapacityratioresourceallocation"  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-requestedtocapacityratioresourceallocation`)
     - section "enabling bin packing using requestedtocapacityratioresourceallocation", block c3  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-requestedtocapacityratioresourceallocation#c3`)

Machine-readable version: `expected.json`.

