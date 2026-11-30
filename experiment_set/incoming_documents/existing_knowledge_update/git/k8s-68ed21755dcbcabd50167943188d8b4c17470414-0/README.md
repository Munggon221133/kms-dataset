# Incoming document `k8s-68ed21755dcbcabd50167943188d8b4c17470414-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `966af4105eb7`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 966af4105eb74e560a94802de272b7b892b4498a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/services/pods-and-endpoint-termination-flow.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-11-20 ("docs: typos").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/services/connect-applications-service.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "creating a service"  (`content/en/docs/tutorials/services/connect-applications-service.md#creating-a-service`)
     - section "creating a service", block p6  (`content/en/docs/tutorials/services/connect-applications-service.md#creating-a-service#p6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

