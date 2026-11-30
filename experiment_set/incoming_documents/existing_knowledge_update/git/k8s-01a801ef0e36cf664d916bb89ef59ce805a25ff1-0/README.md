# Incoming document `k8s-01a801ef0e36cf664d916bb89ef59ce805a25ff1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ec5cf72f0c57`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ec5cf72f0c573a4a333acf2a610973e2ca39f2aa`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/ingress.md` after a documentation change made on 2025-11-26 ("More clearly recommend Gateway API").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/services-networking/ingress-controllers.md`
     - section "intro"  (`content/en/docs/concepts/services-networking/ingress-controllers.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/services-networking/ingress-controllers.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/concepts/services-networking/ingress-controllers.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/concepts/services-networking/ingress-controllers.md#_intro#p3`)
     - section "additional controllers"  (`content/en/docs/concepts/services-networking/ingress-controllers.md#additional-controllers`)
     - section "intro"  (`content/en/docs/concepts/services-networking/ingress-controllers.md#_intro`)
     - section ""  (`content/en/docs/concepts/services-networking/ingress-controllers.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

