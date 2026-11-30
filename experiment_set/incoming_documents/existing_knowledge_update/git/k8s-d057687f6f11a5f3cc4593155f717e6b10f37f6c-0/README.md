# Incoming document `k8s-d057687f6f11a5f3cc4593155f717e6b10f37f6c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b8c26c1b3a68`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b8c26c1b3a68b0112d53f8653de7675d1c54ee78`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/authentication.md` after a documentation change made on 2022-09-10 ("Update service account token documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md`
     - section "use multiple service accounts"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts`)
     - section "use multiple service accounts", block c11  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#c11`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account"  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block c6  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#c6`)
     - section "add imagepullsecrets to a service account > add image pull secret to service account", block c9  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account#c9`)
     - section "use multiple service accounts", block p12  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-multiple-service-accounts#p12`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/services-networking/connect-applications-service.md`

Machine-readable version: `expected.json`.

