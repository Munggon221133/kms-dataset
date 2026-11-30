# Incoming document `k8s-fba4f6cb2f92bcf3eb4d100b1a86ae29c193e5b5-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `226dc4a38039`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 226dc4a38039e0c23f7e431621e3e33fbfefac45`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md` after a documentation change made on 2023-10-26 ("Removed outdated information for SA and Added the Note for Manually created Secret API objects. (#43451)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md`
     - section "manually create an api token for a serviceaccount > manually create a long lived api token for a serviceaccount"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#manually-create-an-api-token-for-a-serviceaccount/manually-create-a-long-lived-api-token-for-a-serviceaccount`)
     - section "manually create an api token for a serviceaccount > manually create a long lived api token for a serviceaccount"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#manually-create-an-api-token-for-a-serviceaccount/manually-create-a-long-lived-api-token-for-a-serviceaccount`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

