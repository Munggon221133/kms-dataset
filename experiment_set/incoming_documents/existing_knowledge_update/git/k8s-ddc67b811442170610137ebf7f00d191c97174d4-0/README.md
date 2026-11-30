# Incoming document `k8s-ddc67b811442170610137ebf7f00d191c97174d4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6852192fc443`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6852192fc4431f1da81f80100d4dbde66bdb352d`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/server-side-apply.md` after a documentation change made on 2021-06-09 ("Fix a few grammar issues and typos (#28332)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/using-api/api-concepts.md`
     - section "standard api terminology"  (`content/en/docs/reference/using-api/api-concepts.md#standard-api-terminology`)
     - section "standard api terminology", block p10  (`content/en/docs/reference/using-api/api-concepts.md#standard-api-terminology#p10`)
     - section "resource versions"  (`content/en/docs/reference/using-api/api-concepts.md#resource-versions`)
     - section "resource versions", block p1  (`content/en/docs/reference/using-api/api-concepts.md#resource-versions#p1`)
     - section "resource versions > the resourceversion parameter"  (`content/en/docs/reference/using-api/api-concepts.md#resource-versions/the-resourceversion-parameter`)
     - section "resource versions > the resourceversion parameter", block p1  (`content/en/docs/reference/using-api/api-concepts.md#resource-versions/the-resourceversion-parameter#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

