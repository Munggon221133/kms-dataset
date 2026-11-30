# Incoming document `k8s-2f1dad3025c9556e1ae6dc3a0b882ef7a8744e3c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `dd5ad375a7ae`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha dd5ad375a7ae3b15837f259f44b0682f676e30fe`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-application/debug-running-pod.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-11-01 ("Clarify Ephemeral Containers RBAC").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/ephemeral-containers.md`
     - section ""  (`content/en/docs/concepts/workloads/pods/ephemeral-containers.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

