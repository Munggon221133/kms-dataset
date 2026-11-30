# Incoming document `k8s-f9365c838da3de02f4fd01d1550a47bbbf03f399-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `7349a0f693cb`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 7349a0f693cb1385ce4412d6f0c0d39fc6121933`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/secret.md` after a documentation change made on 2023-10-09 ("Document snag with stringData and server-side apply").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configmap-secret/managing-secret-using-config-file.md`
     - section "create the secret > specify unencoded data when creating a secret"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-config-file.md#create-the-secret/specify-unencoded-data-when-creating-a-secret`)
     - section "create the secret > specify both data and stringdata"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-config-file.md#create-the-secret/specify-both-data-and-stringdata`)
     - section "create the secret > specify unencoded data when creating a secret"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-config-file.md#create-the-secret/specify-unencoded-data-when-creating-a-secret`)
     - section "create the secret > specify both data and stringdata"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-config-file.md#create-the-secret/specify-both-data-and-stringdata`)

Machine-readable version: `expected.json`.

