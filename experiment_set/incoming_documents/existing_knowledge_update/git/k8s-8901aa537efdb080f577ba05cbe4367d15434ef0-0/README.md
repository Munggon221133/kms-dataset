# Incoming document `k8s-8901aa537efdb080f577ba05cbe4367d15434ef0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d06c906d2b55`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d06c906d2b55e68c6ae3560134b97e256bd56640`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/encrypt-data.md` after a documentation change made on 2024-05-14 ("docs: updates automatics reloading behaviour.").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kms-provider.md`
     - section "encrypting your data with the kms provider"  (`content/en/docs/tasks/administer-cluster/kms-provider.md#encrypting-your-data-with-the-kms-provider`)
     - section "encrypting your data with the kms provider", block l2  (`content/en/docs/tasks/administer-cluster/kms-provider.md#encrypting-your-data-with-the-kms-provider#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

