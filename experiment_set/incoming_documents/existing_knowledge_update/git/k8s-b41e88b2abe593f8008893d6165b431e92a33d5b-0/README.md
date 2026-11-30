# Incoming document `k8s-b41e88b2abe593f8008893d6165b431e92a33d5b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6ec9cf7529a0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6ec9cf7529a067e6ccece0b887ba7190dd419227`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/extend-kubernetes/service-catalog.md` after a documentation change made on 2021-09-10 ("Fix service-catalog usage of apiserver aggregation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md`
     - section "intro"  (`content/en/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation.md#_intro#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

