# Incoming document `k8s-1e70b5c76e2ab0f968bb454e578584bb8bd3bf87-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6530f1d5550f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6530f1d5550f95dc4d7e4e2575ae996e1500f96a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/init-containers.md` after a documentation change made on 2022-09-15 ("Removed usage of docker from replicationControllers, containers, pods and daemonsets").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "alternatives to daemonset > init scripts"  (`content/en/docs/concepts/workloads/controllers/daemonset.md#alternatives-to-daemonset/init-scripts`)
     - section "alternatives to daemonset > init scripts", block l2  (`content/en/docs/concepts/workloads/controllers/daemonset.md#alternatives-to-daemonset/init-scripts#l2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > pod template"  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-template`)
     - section "writing a replicationcontroller spec > pod template", block p5  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-template#p5`)
     - section "alternatives to replicationcontroller > bare pods"  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#alternatives-to-replicationcontroller/bare-pods`)
     - section "alternatives to replicationcontroller > bare pods", block p1  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#alternatives-to-replicationcontroller/bare-pods#p1`)
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "what is a pod"  (`content/en/docs/concepts/workloads/pods/_index.md#what-is-a-pod`)
     - section "what is a pod", block p2  (`content/en/docs/concepts/workloads/pods/_index.md#what-is-a-pod#p2`)
     - section "what is a pod", block p3  (`content/en/docs/concepts/workloads/pods/_index.md#what-is-a-pod#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

