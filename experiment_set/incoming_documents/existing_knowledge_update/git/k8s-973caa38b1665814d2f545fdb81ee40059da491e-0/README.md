# Incoming document `k8s-973caa38b1665814d2f545fdb81ee40059da491e-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ba51164bfceb`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ba51164bfceb5d5867d2cd798dc9eb412dd6a56b`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug-application-cluster/audit.md` after a documentation change made on 2021-04-03 ("Add reference for audit API group").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section "components"  (`content/en/docs/reference/_index.md#components`)
     - section "components", block l1  (`content/en/docs/reference/_index.md#components#l1`)
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l1  (`content/en/docs/reference/_index.md#config-apis#l1`)
     - section "config apis~2"  (`content/en/docs/reference/_index.md#config-apis~2`)
     - section "config apis~2", block l1  (`content/en/docs/reference/_index.md#config-apis~2#l1`)
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

