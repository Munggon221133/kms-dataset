# Incoming document `k8s-bdf538c2cd079b02f43aca7677fa533c60fd47ab-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `3f38325ccb08`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3f38325ccb08895a42382eedac062ed7341876d5`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/decrypt-data.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-09-18 ("Split at-rest decryption into its own page").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/encrypt-data.md`
     - section "whats next"  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#whats-next#l1`)
     - section "decrypting all data"  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#decrypting-all-data`)
     - section "decrypting all data", block p1  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#decrypting-all-data#p1`)
     - section "decrypting all data", block c2  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#decrypting-all-data#c2`)
     - section "decrypting all data", block p3  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#decrypting-all-data#p3`)
     - section "decrypting all data", block c4  (`content/en/docs/tasks/administer-cluster/encrypt-data.md#decrypting-all-data#c4`)

Machine-readable version: `expected.json`.

