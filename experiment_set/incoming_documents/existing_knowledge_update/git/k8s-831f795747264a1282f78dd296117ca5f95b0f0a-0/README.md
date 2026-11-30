# Incoming document `k8s-831f795747264a1282f78dd296117ca5f95b0f0a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c3cb31c17542`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c3cb31c175429b6e143080f7079231be87823816`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/secret.md` after a documentation change made on 2023-02-07 ("Improve wording around Secrets as environment variables").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/inject-data-application/distribute-credentials-secure.md`
     - section "create a pod that has access to the secret data through a volume"  (`content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md#create-a-pod-that-has-access-to-the-secret-data-through-a-volume`)
     - section "define container environment variables using secret data"  (`content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md#define-container-environment-variables-using-secret-data`)
     - section "create a pod that has access to the secret data through a volume"  (`content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md#create-a-pod-that-has-access-to-the-secret-data-through-a-volume`)
     - section "define container environment variables using secret data"  (`content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md#define-container-environment-variables-using-secret-data`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

