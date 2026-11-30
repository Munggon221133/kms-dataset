# Incoming document `k8s-7699d5c79e7b7193a6dbf76f6caab2d6c5ba7f38-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ce682af1516c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ce682af1516c96e19728e959d3e5b9fbc1f3dbf6`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/overview.md` after a documentation change made on 2023-07-20 ("Add note that documents YAML compatibility bug").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/overview/working-with-objects/_index.md`

Machine-readable version: `expected.json`.

