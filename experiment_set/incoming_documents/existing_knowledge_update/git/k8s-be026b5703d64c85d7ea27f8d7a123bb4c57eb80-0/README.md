# Incoming document `k8s-be026b5703d64c85d7ea27f8d7a123bb4c57eb80-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `de653f5883fb`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha de653f5883fbab267cc27489113aa303b2a92982`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/kubernetes-basics/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-07-10 ("Replace html-inline code with shortcodes in the  Learn Kubernetes Basics tutorial").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tutorials/kubernetes-basics/scale/scale-intro.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "scaling overview"  (`content/en/docs/tutorials/kubernetes-basics/scale/scale-intro.md#scaling-overview`)
     - section "scaling overview", block p1  (`content/en/docs/tutorials/kubernetes-basics/scale/scale-intro.md#scaling-overview#p1`)
     - section "scaling overview"  (`content/en/docs/tutorials/kubernetes-basics/scale/scale-intro.md#scaling-overview`)
   - `existing_knowledge_base/tutorials/kubernetes-basics/update/update-intro.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "rolling updates overview"  (`content/en/docs/tutorials/kubernetes-basics/update/update-intro.md#rolling-updates-overview`)
     - section "rolling updates overview", block p1  (`content/en/docs/tutorials/kubernetes-basics/update/update-intro.md#rolling-updates-overview#p1`)
     - section "rolling updates overview"  (`content/en/docs/tutorials/kubernetes-basics/update/update-intro.md#rolling-updates-overview`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

