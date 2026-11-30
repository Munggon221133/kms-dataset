# Incoming document `k8s-db787b5114e6a58bd9020b606a6e3ab3cdf71619-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c5778fd5c05d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c5778fd5c05d51f12235e6202920223e3498ca92`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/run-application/force-delete-stateful-set-pod.md` after a documentation change made on 2023-02-24 ("Clean up page in tasks/run-application").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (6):**
   - `existing_knowledge_base/tasks/run-application/access-api-from-pod.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "accessing the api from within a pod > using official client libraries"  (`content/en/docs/tasks/run-application/access-api-from-pod.md#accessing-the-api-from-within-a-pod/using-official-client-libraries`)
     - section "accessing the api from within a pod > using official client libraries", block l2  (`content/en/docs/tasks/run-application/access-api-from-pod.md#accessing-the-api-from-within-a-pod/using-official-client-libraries#l2`)
     - section "accessing the api from within a pod > without using a proxy"  (`content/en/docs/tasks/run-application/access-api-from-pod.md#accessing-the-api-from-within-a-pod/without-using-a-proxy`)
     - section "accessing the api from within a pod > without using a proxy", block c4  (`content/en/docs/tasks/run-application/access-api-from-pod.md#accessing-the-api-from-within-a-pod/without-using-a-proxy#c4`)
   - `existing_knowledge_base/tasks/run-application/configure-pdb.md`
     - section "before you begin"  (`content/en/docs/tasks/run-application/configure-pdb.md#before-you-begin`)
     - section "before you begin", block l2  (`content/en/docs/tasks/run-application/configure-pdb.md#before-you-begin#l2`)
     - section "specifying a poddisruptionbudget"  (`content/en/docs/tasks/run-application/configure-pdb.md#specifying-a-poddisruptionbudget`)
     - section "specifying a poddisruptionbudget", block l2  (`content/en/docs/tasks/run-application/configure-pdb.md#specifying-a-poddisruptionbudget#l2`)
   - `existing_knowledge_base/tasks/run-application/delete-stateful-set.md`
     - section "before you begin"  (`content/en/docs/tasks/run-application/delete-stateful-set.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/tasks/run-application/delete-stateful-set.md#before-you-begin#l1`)
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
     - section "how does a horizontalpodautoscaler work"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-a-horizontalpodautoscaler-work`)
     - section "how does a horizontalpodautoscaler work", block l9  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-a-horizontalpodautoscaler-work#l9`)
     - section "how does a horizontalpodautoscaler work > algorithm details"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-a-horizontalpodautoscaler-work/algorithm-details`)
     - section "how does a horizontalpodautoscaler work > algorithm details", block p7  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-a-horizontalpodautoscaler-work/algorithm-details#p7`)
     - section "how does a horizontalpodautoscaler work > algorithm details", block p13  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-a-horizontalpodautoscaler-work/algorithm-details#p13`)
     - section "stability of workload scale"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#stability-of-workload-scale`)
     - section "stability of workload scale", block p1  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#stability-of-workload-scale#p1`)
     - section "support for metrics apis"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-metrics-apis`)
     - section "support for metrics apis", block l2  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-metrics-apis#l2`)
     - section "support for horizontalpodautoscaler in kubectl"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-horizontalpodautoscaler-in-kubectl`)
     - section "support for horizontalpodautoscaler in kubectl", block p2  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-horizontalpodautoscaler-in-kubectl#p2`)
     - section "implicit maintenance mode deactivation > migrating deployments and statefulsets to horizontal autoscaling"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#implicit-maintenance-mode-deactivation/migrating-deployments-and-statefulsets-to-horizontal-autoscaling`)
     - section "implicit maintenance mode deactivation > migrating deployments and statefulsets to horizontal autoscaling", block l3  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#implicit-maintenance-mode-deactivation/migrating-deployments-and-statefulsets-to-horizontal-autoscaling#l3`)
     - section "whats next"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#whats-next`)
     - section "whats next", block l3  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#whats-next#l3`)
   - `existing_knowledge_base/tasks/run-application/run-replicated-stateful-application.md`
     - section "before you begin"  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#before-you-begin#l1`)
     - section "objectives"  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#objectives`)
     - section "objectives", block l1  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#objectives#l1`)
     - section "whats next"  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#whats-next#l1`)
   - `existing_knowledge_base/tasks/run-application/scale-stateful-set.md`
     - section "before you begin"  (`content/en/docs/tasks/run-application/scale-stateful-set.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/tasks/run-application/scale-stateful-set.md#before-you-begin#l1`)
     - section "whats next"  (`content/en/docs/tasks/run-application/scale-stateful-set.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/run-application/scale-stateful-set.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

