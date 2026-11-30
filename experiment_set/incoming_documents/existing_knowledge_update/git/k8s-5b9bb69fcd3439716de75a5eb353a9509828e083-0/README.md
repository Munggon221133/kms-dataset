# Incoming document `k8s-5b9bb69fcd3439716de75a5eb353a9509828e083-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `99fd007dd92b`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 99fd007dd92b2a4dcc7b42d0cd80231360b76187`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/kubectl/conventions.md` after a documentation change made on 2025-11-25 ("Publish blog article "Kubernetes Configuration Good Practices"").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/concepts/configuration/overview.md`
   - `existing_knowledge_base/concepts/overview/working-with-objects/_index.md`
   - `existing_knowledge_base/reference/kubectl/_index.md`

Machine-readable version: `expected.json`.

