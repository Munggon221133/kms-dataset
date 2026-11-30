# Incoming document `k8s-a8d1e8c72caa4af3ec8cfe044979446244954744-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `74e1f8fb32fe`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 74e1f8fb32fe0a6899944d987875584f77be2dc4`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configmap-secret/managing-secret-using-kustomize.md` after a documentation change made on 2022-11-23 ("Tweak tasks/configmap-secret").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configmap-secret/managing-secret-using-kubectl.md`
     - section "create a secret > verify the secret", block c4  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kubectl.md#create-a-secret/verify-the-secret#c4`)
     - section "create a secret > decode the secret"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kubectl.md#create-a-secret/decode-the-secret`)
     - section "create a secret > decode the secret", block l1  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kubectl.md#create-a-secret/decode-the-secret#l1`)
     - section "whats next"  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kubectl.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configmap-secret/managing-secret-using-kubectl.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

