# Incoming document `k8s-67e3bb86a4c3a8fa4814f7f6fa87b0cc3c01ec88-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f94825a66317`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f94825a663175c87b0d66ea3b025863cd8113bd8`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/_index.md` after a documentation change made on 2024-04-22 ("Config API reference for v1.30").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/administer-cluster/decrypt-data.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "whats next"  (`content/en/docs/tasks/administer-cluster/decrypt-data.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/administer-cluster/decrypt-data.md#whats-next#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/encrypt-data.md`
     - section "x > whats next"  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#x/whats-next`)
     - section "x > whats next", block l1  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#x/whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

