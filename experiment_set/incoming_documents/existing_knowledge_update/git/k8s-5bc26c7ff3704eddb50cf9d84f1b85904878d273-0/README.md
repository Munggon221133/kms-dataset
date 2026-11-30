# Incoming document `k8s-5bc26c7ff3704eddb50cf9d84f1b85904878d273-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `411c31a0bcfa`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 411c31a0bcfabec7871d01db8d29ff0bd9231042`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md` after a documentation change made on 2024-08-14 ("Clarify expiration time for service accounts and tokens of pods pending deletion despite finalizers").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
     - section "bound service account tokens"  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#bound-service-account-tokens`)
     - section "bound service account tokens", block p4  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#bound-service-account-tokens#p4`)

Machine-readable version: `expected.json`.

