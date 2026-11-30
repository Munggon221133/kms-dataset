# Incoming document `k8s-7315ec828fc0ffd71036c7c7a4c88d88de99d875-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `aa36cd50e119`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha aa36cd50e11992f853810799c1e3f337859304bb`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/deployment.md` after a documentation change made on 2022-12-17 ("Recommend DNS Labels for workload controller names").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (5):**
   - `existing_knowledge_base/concepts/workloads/controllers/cron-jobs.md`
     - section "intro"  (`content/en/docs/concepts/workloads/controllers/cron-jobs.md#_intro`)
     - section "intro", block p8  (`content/en/docs/concepts/workloads/controllers/cron-jobs.md#_intro#p8`)
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "writing a job spec"  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec`)
     - section "writing a job spec", block p1  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec#p1`)
     - section "writing a job spec"  (`content/en/docs/concepts/workloads/controllers/job.md#writing-a-job-spec`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest"  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest`)
     - section "writing a replicaset manifest", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec"  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec`)
     - section "writing a replicationcontroller spec", block p1  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec#p1`)
     - section ""  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "components"  (`content/en/docs/concepts/workloads/controllers/statefulset.md#components`)
     - section "components", block p5  (`content/en/docs/concepts/workloads/controllers/statefulset.md#components#p5`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`

Machine-readable version: `expected.json`.

