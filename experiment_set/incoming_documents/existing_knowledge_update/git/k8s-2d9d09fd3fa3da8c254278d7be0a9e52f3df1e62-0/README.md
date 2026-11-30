# Incoming document `k8s-2d9d09fd3fa3da8c254278d7be0a9e52f3df1e62-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6d52a3d191aa`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6d52a3d191aa435e4a473200f9ae681b687663a6`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/job.md` after a documentation change made on 2023-09-14 ("Update Job as suitable for scientific computing").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/job/job-with-pod-to-pod-communication.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "starting a job with pod to pod communication"  (`content/en/docs/tasks/job/job-with-pod-to-pod-communication.md#starting-a-job-with-pod-to-pod-communication`)
     - section "starting a job with pod to pod communication", block l2  (`content/en/docs/tasks/job/job-with-pod-to-pod-communication.md#starting-a-job-with-pod-to-pod-communication#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

