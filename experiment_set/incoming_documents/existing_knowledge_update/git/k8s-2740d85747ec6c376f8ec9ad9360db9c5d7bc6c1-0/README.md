# Incoming document `k8s-2740d85747ec6c376f8ec9ad9360db9c5d7bc6c1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `532affacb0d7`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 532affacb0d797f4724dea663d571e0b6dee08b8`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/scheduling/config.md` after a documentation change made on 2021-12-08 ("Configuration API for v1.23").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l2  (`content/en/docs/reference/_index.md#config-apis#l2`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (5):
   - `existing_knowledge_base/concepts/cluster-administration/system-traces.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/scheduling-eviction/kube-scheduler.md`
   - `existing_knowledge_base/concepts/scheduling-eviction/scheduler-perf-tuning.md`
   - `existing_knowledge_base/reference/scheduling/policies.md`
   - `existing_knowledge_base/tasks/extend-kubernetes/configure-multiple-schedulers.md`

Machine-readable version: `expected.json`.

