# Incoming document `k8s-7a6568cfa6201a07359a3b802ca48e135471d49b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `804e0f006779`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 804e0f006779beb3807f89dff3a27d83d77a1b5a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/job.md` after a documentation change made on 2026-04-23 ("Rename EnableWorkloadWithJob feature gate references to WorkloadWithJob").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/workload-api/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "gang scheduling with jobs"  (`content/en/docs/concepts/workloads/workload-api/_index.md#gang-scheduling-with-jobs`)
     - section "gang scheduling with jobs", block p1  (`content/en/docs/concepts/workloads/workload-api/_index.md#gang-scheduling-with-jobs#p1`)
     - section "gang scheduling with jobs", block p2  (`content/en/docs/concepts/workloads/workload-api/_index.md#gang-scheduling-with-jobs#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

