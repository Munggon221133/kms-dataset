# Incoming document `k8s-502cdd5a25a3a6f4c9212bd76b283e58c093b466-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a3eddd3f0896`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a3eddd3f08964e0e82bc42b09b7e7bd1dc6a2dda`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/kubernetes-basics/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-01-15 ("Discover learn environment page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/setup/_index.md`
     - section "learning environment"  (`content/en/docs/setup/_index.md#learning-environment`)
     - section "learning environment", block p1  (`content/en/docs/setup/_index.md#learning-environment#p1`)
   - `existing_knowledge_base/tasks/tools/_index.md`
     - section ""  (`content/en/docs/tasks/tools/_index.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

