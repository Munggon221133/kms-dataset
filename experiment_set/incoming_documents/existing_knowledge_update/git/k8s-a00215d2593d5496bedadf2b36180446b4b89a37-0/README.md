# Incoming document `k8s-a00215d2593d5496bedadf2b36180446b4b89a37-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `81216206d0b7`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 81216206d0b781f880970686062bd89f9e5ee9a7`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-cluster/resource-metrics-pipeline.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-11-29 ("Split out kubelet instrumentation details into reference page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

