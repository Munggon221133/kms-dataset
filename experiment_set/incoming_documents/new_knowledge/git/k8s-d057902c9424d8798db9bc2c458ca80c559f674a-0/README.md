# Incoming document `k8s-d057902c9424d8798db9bc2c458ca80c559f674a-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `b754963fc999`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b754963fc999ded754282af8d3ad18e95b0fabd2`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/logging/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-08-19 ("Updating doc with Logging and Monitoring information for kubernetes").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/debug/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/debug/_index.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/debug/_index.md#_intro#p1`)
     - section "intro", block l2  (`content/en/docs/tasks/debug/_index.md#_intro#l2`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/tasks/debug/monitoring/_index.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

