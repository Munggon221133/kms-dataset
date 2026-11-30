# Incoming document `k8s-5b373f5bb97b132eaee17d71ef453cad2181b480-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `23a158b6a531`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 23a158b6a531e381c805777243228a94b0d99dfc`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/job.md` after a documentation change made on 2021-09-28 ("Update “What's next” section of Workloads concept pages (#29730)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (7):**
   - `existing_knowledge_base/concepts/workloads/controllers/cron-jobs.md`
     - section "whats next"  (`content/en/docs/concepts/workloads/controllers/cron-jobs.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/concepts/workloads/controllers/cron-jobs.md#whats-next#p1`)
     - section "whats next", block p2  (`content/en/docs/concepts/workloads/controllers/cron-jobs.md#whats-next#p2`)
     - section "whats next"  (`content/en/docs/concepts/workloads/controllers/cron-jobs.md#whats-next`)
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section ""  (`content/en/docs/concepts/workloads/controllers/daemonset.md`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section ""  (`content/en/docs/concepts/workloads/controllers/deployment.md`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section ""  (`content/en/docs/concepts/workloads/controllers/replicaset.md`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "for more information"  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#for-more-information`)
     - section "for more information", block p1  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#for-more-information#p1`)
     - section ""  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "whats next"  (`content/en/docs/concepts/workloads/controllers/statefulset.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/controllers/statefulset.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/_index.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/pods/_index.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

