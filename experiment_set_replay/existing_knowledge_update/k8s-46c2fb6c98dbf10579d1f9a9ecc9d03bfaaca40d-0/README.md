# Incoming document `k8s-46c2fb6c98dbf10579d1f9a9ecc9d03bfaaca40d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `304bf1bc5395`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 304bf1bc5395e164378b3cb07f8ea718e99b3af1`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/stateless-application/guestbook.md` after a documentation change made on 2021-06-18 ("Updating tutorial to match source").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/_index.md`
     - section "stateless applications"  (`content/en/docs/tutorials/_index.md#stateless-applications`)
     - section "stateless applications", block l1  (`content/en/docs/tutorials/_index.md#stateless-applications#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

