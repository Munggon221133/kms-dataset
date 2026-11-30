# Incoming document `k8s-1a5c82baf76a9d21daff51dd68a68fe306e37b3f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ba22677b4caf`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ba22677b4cafdb986a830430fb5ad7a21f13c1fd`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/working-with-objects/names.md` after a documentation change made on 2021-07-27 ("Fix service name requirement").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "defining a service"  (`content/en/docs/concepts/services-networking/service.md#defining-a-service`)
     - section "defining a service", block p1  (`content/en/docs/concepts/services-networking/service.md#defining-a-service#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

