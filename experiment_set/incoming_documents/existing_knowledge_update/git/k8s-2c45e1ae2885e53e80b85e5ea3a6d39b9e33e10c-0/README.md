# Incoming document `k8s-2c45e1ae2885e53e80b85e5ea3a6d39b9e33e10c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f9db454ee94a`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f9db454ee94a5ff6693b9f18197affe5e499c9ed`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/manage-resources-containers.md` after a documentation change made on 2024-07-12 ("Add caution for using memory-backed emptydir (#44949)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/storage/volumes.md`
     - section "types of volumes > emptydir"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/emptydir`)
     - section "types of volumes > emptydir", block p7  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/emptydir#p7`)
     - section "types of volumes > emptydir"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/emptydir`)

Machine-readable version: `expected.json`.

