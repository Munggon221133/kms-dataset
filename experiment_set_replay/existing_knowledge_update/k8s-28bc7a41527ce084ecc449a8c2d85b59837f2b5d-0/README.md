# Incoming document `k8s-28bc7a41527ce084ecc449a8c2d85b59837f2b5d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `dd2f06f64a3c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha dd2f06f64a3c349385ebfe5b814c3b1e1a1a7d5c`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/garbage-collection.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-08-20 ("Add note on owner references back to garbage collection page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/overview/working-with-objects/owners-dependents.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "owner references in object specifications"  (`content/en/docs/concepts/overview/working-with-objects/owners-dependents.md#owner-references-in-object-specifications`)
     - section "owner references in object specifications"  (`content/en/docs/concepts/overview/working-with-objects/owners-dependents.md#owner-references-in-object-specifications`)

Machine-readable version: `expected.json`.

