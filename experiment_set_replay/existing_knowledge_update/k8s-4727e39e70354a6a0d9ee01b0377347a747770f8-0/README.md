# Incoming document `k8s-4727e39e70354a6a0d9ee01b0377347a747770f8-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `9115aaa460d5`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 9115aaa460d5cee27d2661be0bb0616ea8e29c8b`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/encrypt-data.md` after a documentation change made on 2022-02-13 ("Add configuration reference for API server encryption").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l2  (`content/en/docs/reference/_index.md#config-apis#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

