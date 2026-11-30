# Incoming document `k8s-fa882c6ac342b1500fc86ae0f0cb917ac2df1dc0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `faa7ed23c7ad`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha faa7ed23c7ad1b45866d83ef0d105c59c1adb9b1`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/daemonset.md` after a documentation change made on 2021-09-15 ("Replace cascade=false -> cascade=orphan").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "advanced usage > specifying your own pod selector"  (`content/en/docs/concepts/workloads/controllers/job.md#advanced-usage/specifying-your-own-pod-selector`)
     - section "advanced usage > specifying your own pod selector", block p5  (`content/en/docs/concepts/workloads/controllers/job.md#advanced-usage/specifying-your-own-pod-selector#p5`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "working with replicationcontrollers > deleting only a replicationcontroller"  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#working-with-replicationcontrollers/deleting-only-a-replicationcontroller`)
     - section "working with replicationcontrollers > deleting only a replicationcontroller", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#working-with-replicationcontrollers/deleting-only-a-replicationcontroller#p2`)
   - `existing_knowledge_base/tasks/administer-cluster/use-cascading-deletion.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "delete owner objects and orphan dependents"  (`content/en/docs/tasks/administer-cluster/use-cascading-deletion.md#delete-owner-objects-and-orphan-dependents`)
     - section "delete owner objects and orphan dependents", block c10  (`content/en/docs/tasks/administer-cluster/use-cascading-deletion.md#delete-owner-objects-and-orphan-dependents#c10`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

