# Incoming document `k8s-0a218ec12cac67baa3e84d9688d9e12ed3143d35-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e521b983590b`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e521b983590b1fe1b4973751cc6d8ca7f52326b3`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/kubernetes-api.md` after a documentation change made on 2025-01-08 ("Fix feature gate name conflicts (1/2)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/security/apparmor.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tutorials/security/apparmor.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tutorials/security/apparmor.md#_intro#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

