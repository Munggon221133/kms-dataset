# Incoming document `k8s-dd7e4e3e4aa921149e55552e99db54140360a91d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ee9f321a3a5b`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ee9f321a3a5b4921a2b31fb5d7d574fc453d35a2`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/certificates.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-03-18 ("Correct openssl command for certificate generation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/extend-kubernetes/setup-konnectivity.md`
     - section "configure the konnectivity service"  (`content/en/docs/tasks/extend-kubernetes/setup-konnectivity.md#configure-the-konnectivity-service`)
     - section "configure the konnectivity service", block c6  (`content/en/docs/tasks/extend-kubernetes/setup-konnectivity.md#configure-the-konnectivity-service#c6`)
   - `existing_knowledge_base/tutorials/services/connect-applications-service.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "securing the service"  (`content/en/docs/tutorials/services/connect-applications-service.md#securing-the-service`)
     - section "securing the service", block c19  (`content/en/docs/tutorials/services/connect-applications-service.md#securing-the-service#c19`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

