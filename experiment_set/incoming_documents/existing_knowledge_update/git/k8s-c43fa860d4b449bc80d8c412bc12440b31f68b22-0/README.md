# Incoming document `k8s-c43fa860d4b449bc80d8c412bc12440b31f68b22-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `78c9f5b67a19`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 78c9f5b67a198493a17c0b48133a5836acc7ea12`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/tools/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-01-11 ("Mention Headlamp within docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/cluster-administration/addons.md`
     - section "visualization amp control"  (`content/en/docs/concepts/cluster-administration/addons.md#visualization-amp-control`)
     - section "visualization amp control", block l1  (`content/en/docs/concepts/cluster-administration/addons.md#visualization-amp-control#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

