# Incoming document `k8s-8c93dfd3089e040148df227951e248c87200c9a6-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `17e7288dd2c8`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 17e7288dd2c8286387b55fae4593a6b3439c149d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/policy/limit-range.md` after a documentation change made on 2022-10-10 ("Revise and update LimitRange concept").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-default-namespace.md`
     - section "what if you specify a containers request but not its limit"  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-default-namespace.md#what-if-you-specify-a-containers-request-but-not-its-limit`)
     - section "what if you specify a containers request but not its limit"  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-default-namespace.md#what-if-you-specify-a-containers-request-but-not-its-limit`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

