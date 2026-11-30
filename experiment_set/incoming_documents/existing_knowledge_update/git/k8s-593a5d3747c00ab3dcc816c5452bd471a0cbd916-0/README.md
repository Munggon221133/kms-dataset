# Incoming document `k8s-593a5d3747c00ab3dcc816c5452bd471a0cbd916-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6ee58cd67b9f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6ee58cd67b9f57e3ab477fc2ee5a11ec708b5e22`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/kubectl/cheatsheet.md` after a documentation change made on 2022-05-31 ("Fix typos in tasks docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/tasks/debug/debug-cluster/local-debugging.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "connecting your local machine to a remote kubernetes cluster"  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#connecting-your-local-machine-to-a-remote-kubernetes-cluster`)
     - section "connecting your local machine to a remote kubernetes cluster", block p1  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#connecting-your-local-machine-to-a-remote-kubernetes-cluster#p1`)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
     - section "webhook conversion > configure customresourcedefinition to use conversion webhooks"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/configure-customresourcedefinition-to-use-conversion-webhooks`)
     - section "webhook conversion > configure customresourcedefinition to use conversion webhooks", block c2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/configure-customresourcedefinition-to-use-conversion-webhooks#c2`)
     - section "webhook conversion > configure customresourcedefinition to use conversion webhooks", block c3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/configure-customresourcedefinition-to-use-conversion-webhooks#c3`)
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
     - section "configurable scaling behavior > stabilization window"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#configurable-scaling-behavior/stabilization-window`)
     - section "configurable scaling behavior > stabilization window", block p1  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#configurable-scaling-behavior/stabilization-window#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

