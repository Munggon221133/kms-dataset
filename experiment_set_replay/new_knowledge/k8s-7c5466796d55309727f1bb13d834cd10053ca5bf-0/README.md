# Incoming document `k8s-7c5466796d55309727f1bb13d834cd10053ca5bf-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `d41a4597a8bc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d41a4597a8bc5e3983a35f85eb62765037da796b`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/what-happens-on-restart.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-06-30 ("what happens on restart page").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)
     - section "intro", block l2  (`content/en/docs/reference/node/_index.md#_intro#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

