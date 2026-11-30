# Incoming document `k8s-0d6f6ae4ca5166a94b8e3cb034efec658856b3b9-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `92a68c70ab62`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 92a68c70ab622c3ed1be8587c3c98a225df5e379`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/job/indexed-parallel-processing-static.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-11-19 ("Use kubectl to wait for Jobs to succeed").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/job/coarse-parallel-processing-work-queue.md`
     - section "running the job"  (`content/en/docs/tasks/job/coarse-parallel-processing-work-queue.md#running-the-job`)
     - section "running the job", block p3  (`content/en/docs/tasks/job/coarse-parallel-processing-work-queue.md#running-the-job#p3`)
     - section "running the job", block p6  (`content/en/docs/tasks/job/coarse-parallel-processing-work-queue.md#running-the-job#p6`)
     - section "running the job"  (`content/en/docs/tasks/job/coarse-parallel-processing-work-queue.md#running-the-job`)
   - `existing_knowledge_base/tasks/job/fine-parallel-processing-work-queue.md`
     - section "running the job"  (`content/en/docs/tasks/job/fine-parallel-processing-work-queue.md#running-the-job`)
     - section "running the job", block c4  (`content/en/docs/tasks/job/fine-parallel-processing-work-queue.md#running-the-job#c4`)
     - section "running the job"  (`content/en/docs/tasks/job/fine-parallel-processing-work-queue.md#running-the-job`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

