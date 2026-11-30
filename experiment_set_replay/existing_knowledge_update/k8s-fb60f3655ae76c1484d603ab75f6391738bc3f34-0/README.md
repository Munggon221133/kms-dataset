# Incoming document `k8s-fb60f3655ae76c1484d603ab75f6391738bc3f34-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `aa85ef988f29`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha aa85ef988f294fa4108b4129c29d65169c7c60f9`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/autoscaling/horizontal-pod-autoscale.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-03-18 ("fix: replace deprecated argument `--cpu-percent` with `--cpu`").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "scaling a deployment"  (`content/en/docs/concepts/workloads/controllers/deployment.md#scaling-a-deployment`)
     - section "scaling a deployment", block c6  (`content/en/docs/concepts/workloads/controllers/deployment.md#scaling-a-deployment#c6`)
   - `existing_knowledge_base/reference/kubectl/_index.md`
     - section "operations"  (`content/en/docs/reference/kubectl/_index.md#operations`)
     - section "operations", block t2  (`content/en/docs/reference/kubectl/_index.md#operations#t2`)
   - `existing_knowledge_base/reference/using-api/server-side-apply.md`
     - section "transferring ownership"  (`content/en/docs/reference/using-api/server-side-apply.md#transferring-ownership`)
     - section "transferring ownership", block c8  (`content/en/docs/reference/using-api/server-side-apply.md#transferring-ownership#c8`)
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale-walkthrough.md`
     - section "create the horizontalpodautoscaler"  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#create-the-horizontalpodautoscaler`)
     - section "create the horizontalpodautoscaler", block c6  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#create-the-horizontalpodautoscaler#c6`)

Machine-readable version: `expected.json`.

