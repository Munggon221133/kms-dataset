# Incoming document `k8s-43a8d5d5907cbf5b41355fcdb7c8dd3b18fe491b-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `8997daa96ef8`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 8997daa96ef87338c1a471ac4fe81230f122a9ed`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/job/job-with-pod-to-pod-communication.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-11-30 ("Update Job docs to include info about enabling pod-to-pod communication within a job using pod hostnames (#37771)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "writing a job spec > completion mode"  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec/completion-mode`)
     - section "writing a job spec > completion mode", block l3  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec/completion-mode#l3`)
     - section "job patterns"  (`content/en/docs/concepts/workloads/controllers/job.md#job-patterns`)
     - section "job patterns", block t6  (`content/en/docs/concepts/workloads/controllers/job.md#job-patterns#t6`)
     - section "job patterns", block t9  (`content/en/docs/concepts/workloads/controllers/job.md#job-patterns#t9`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

