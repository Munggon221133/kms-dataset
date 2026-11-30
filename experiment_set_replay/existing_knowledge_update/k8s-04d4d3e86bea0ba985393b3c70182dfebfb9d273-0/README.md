# Incoming document `k8s-04d4d3e86bea0ba985393b3c70182dfebfb9d273-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `163fae3feedb`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 163fae3feedb0ac1283edc89f877ae8b69f8485c`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/storage-capacity.md` after a documentation change made on 2021-12-05 ("Reorder storage concepts").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "intro"  (`content/en/docs/concepts/storage/persistent-volumes.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#_intro#p1`)
   - `existing_knowledge_base/concepts/storage/projected-volumes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/concepts/storage/projected-volumes.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/storage/projected-volumes.md#_intro#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

