# Incoming document `k8s-8e737b26da867d02b4b31e7047fd3a04e2a8221a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d519007384b2`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d519007384b2892a7b4432006afb28d70e480b07`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/secret.md` after a documentation change made on 2021-07-11 ("[en] Fix secret -> secrets in titles").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/configmap-secret/managing-secret-using-config-file.md`
     - section "whats next"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-config-file.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configmap-secret/managing-secret-using-config-file.md#whats-next#l1`)
   - `existing_knowledge_base/tasks/configmap-secret/managing-secret-using-kustomize.md`
     - section "whats next"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kustomize.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kustomize.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

