# Incoming document `k8s-bbeb5184a704aa56904e56ef3a65695433d88a3b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `097bf85ed8a3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 097bf85ed8a345a3453bff242d31b24f7379bfb7`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md` after a documentation change made on 2021-12-05 ("Add recommendation for Deployment when HPA is enabled").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "writing a deployment spec > replicas"  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/replicas`)
     - section "writing a deployment spec > replicas"  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/replicas`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "rolling updates"  (`content/en/docs/concepts/workloads/controllers/statefulset.md#rolling-updates`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

