# Incoming document `k8s-6bc8f405ac856d2b005e22ee0ef487374b110436-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f5322215937d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f5322215937d2137070cd3c46c3a307a8f4cdcef`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/working-with-objects/labels.md` after a documentation change made on 2024-08-22 ("Added watch to glossary").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "pausing and resuming a rollout of a deployment"  (`content/en/docs/concepts/workloads/controllers/deployment.md#pausing-and-resuming-a-rollout-of-a-deployment`)
     - section "pausing and resuming a rollout of a deployment", block l2  (`content/en/docs/concepts/workloads/controllers/deployment.md#pausing-and-resuming-a-rollout-of-a-deployment#l2`)
   - `existing_knowledge_base/reference/using-api/api-concepts.md`
     - section "intro"  (`content/en/docs/reference/using-api/api-concepts.md#_intro`)
     - section "intro", block p3  (`content/en/docs/reference/using-api/api-concepts.md#_intro#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

