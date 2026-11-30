# Incoming document `k8s-27ea28db8fd92ae9d2411b24ca51610c22c60945-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `5cc2a00a7ad0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5cc2a00a7ad0f2ba1cfbfcafa0958f9dfa7c93a0`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/cluster-management/kubelet-standalone.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-10-16 ("Add Tutorial Running Kubelet in Standalone Mode").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/_index.md`
     - section ""  (`content/en/docs/tutorials/_index.md`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/tutorials/cluster-management/_index.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

