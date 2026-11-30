# Incoming document `k8s-a10763d1602b1f0e48de18adb1b0d119807502f3-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `38418fbc9f11`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 38418fbc9f11524a832aa2f1fd03f696e7f5594a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-01-23 ("Improvement: Added shell code block snippet to the commands.").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "clean up"  (`content/en/docs/tutorials/security/ns-level-pss.md#clean-up`)
     - section "clean up", block p1  (`content/en/docs/tutorials/security/ns-level-pss.md#clean-up#p1`)
     - section "clean up"  (`content/en/docs/tutorials/security/ns-level-pss.md#clean-up`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

