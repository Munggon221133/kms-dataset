# Incoming document `k8s-68c8aaaabb61bd071cb7419a926bbc58a945095d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `fbc1ab9de942`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha fbc1ab9de9424dd8472d48d888e4741fae92d362`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/autoscaling.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-12-18 ("Reorganize autoscaling docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (8):**
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
     - section "whats next"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#whats-next#p1`)
   - `existing_knowledge_base/concepts/workloads/autoscaling/vertical-pod-autoscale.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "whats next"  (`content/en/docs/concepts/workloads/autoscaling/vertical-pod-autoscale.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/concepts/workloads/autoscaling/vertical-pod-autoscale.md#whats-next#p1`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "scaling a deployment"  (`content/en/docs/concepts/workloads/controllers/deployment.md#scaling-a-deployment`)
     - section "scaling a deployment", block p5  (`content/en/docs/concepts/workloads/controllers/deployment.md#scaling-a-deployment#p5`)
     - section "writing a deployment spec > replicas"  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/replicas`)
     - section "writing a deployment spec > replicas", block p3  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/replicas#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "persistentvolumeclaim retention > replicas"  (`content/en/docs/concepts/workloads/controllers/statefulset.md#persistentvolumeclaim-retention/replicas`)
     - section "persistentvolumeclaim retention > replicas", block p3  (`content/en/docs/concepts/workloads/controllers/statefulset.md#persistentvolumeclaim-retention/replicas#p3`)
   - `existing_knowledge_base/concepts/workloads/management.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "scaling your application"  (`content/en/docs/concepts/workloads/management.md#scaling-your-application`)
     - section "scaling your application", block p11  (`content/en/docs/concepts/workloads/management.md#scaling-your-application#p11`)
   - `existing_knowledge_base/tasks/debug/debug-cluster/resource-metrics-pipeline.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/debug/debug-cluster/resource-metrics-pipeline.md#_intro`)
     - section "intro", block p2  (`content/en/docs/tasks/debug/debug-cluster/resource-metrics-pipeline.md#_intro#p2`)
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale-walkthrough.md`
     - section "intro"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#_intro#p1`)
     - section "create the horizontalpodautoscaler"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#create-the-horizontalpodautoscaler`)
     - section "create the horizontalpodautoscaler", block p4  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#create-the-horizontalpodautoscaler#p4`)
   - `existing_knowledge_base/tutorials/kubernetes-basics/scale/scale-intro.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "scaling overview"  (`content/en/docs/tutorials/kubernetes-basics/scale/scale-intro.md#scaling-overview`)
     - section "scaling overview", block p4  (`content/en/docs/tutorials/kubernetes-basics/scale/scale-intro.md#scaling-overview#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

