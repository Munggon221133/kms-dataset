# Incoming document `k8s-d0285498d2a584458342695eb072b37ae2047114-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b9eef4a7fe2c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b9eef4a7fe2c3ef0770bd478c5222b170e06e8aa`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-application/debug-pods.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-11-13 ("Troubleshooting for job pod finalizers").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "advanced usage > job tracking with finalizers"  (`content/en/docs/concepts/workloads/controllers/job.md#advanced-usage/job-tracking-with-finalizers`)
     - section "advanced usage > job tracking with finalizers"  (`content/en/docs/concepts/workloads/controllers/job.md#advanced-usage/job-tracking-with-finalizers`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

