# Incoming document `k8s-9b9d76530ef5e6c9cab819e5f144921cc4ceaac8-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `0c5cb411ea7a`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0c5cb411ea7aff5070542c88f8a14176519ebb40`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/sidecar-containers.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-12-11 ("Add a new concept page for Sidecar containers").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/pods/init-containers.md`
     - section "intro"  (`content/en/docs/concepts/workloads/pods/init-containers.md#_intro`)
     - section "understanding init containers > differences from regular containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#understanding-init-containers/differences-from-regular-containers`)
     - section "understanding init containers > differences from regular containers", block p2  (`content/en/docs/concepts/workloads/pods/init-containers.md#understanding-init-containers/differences-from-regular-containers#p2`)
     - section "detailed behavior > resource sharing within containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers`)
     - section "detailed behavior > resource sharing within containers", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#p1`)
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/init-containers.md#whats-next`)
     - section "detailed behavior > api for sidecar containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers`)
     - section "detailed behavior > api for sidecar containers", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p1`)
     - section "detailed behavior > api for sidecar containers", block p2  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p2`)
     - section "detailed behavior > api for sidecar containers", block p3  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p3`)
     - section "detailed behavior > api for sidecar containers", block p4  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p4`)
     - section "detailed behavior > api for sidecar containers", block p5  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p5`)
     - section "detailed behavior > api for sidecar containers", block p6  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p6`)
     - section "detailed behavior > api for sidecar containers", block p7  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p7`)
     - section "detailed behavior > api for sidecar containers", block p8  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p8`)
     - section "detailed behavior > api for sidecar containers", block p9  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p9`)
     - section "detailed behavior > api for sidecar containers", block p10  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p10`)
     - section "detailed behavior > api for sidecar containers", block p11  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p11`)
     - section "detailed behavior > api for sidecar containers", block p12  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/api-for-sidecar-containers#p12`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/pods/init-containers.md#whats-next#l1`)
     - section "intro"  (`content/en/docs/concepts/workloads/pods/init-containers.md#_intro`)
     - section "understanding init containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#understanding-init-containers`)
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/init-containers.md#whats-next`)
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "container restart policy"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-restart-policy`)
     - section "container restart policy", block p2  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-restart-policy#p2`)
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#whats-next#l1`)
     - section "container restart policy"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-restart-policy`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

