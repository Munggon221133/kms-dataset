# Incoming document `k8s-ee65466c3b302d5d98d6e3b99544e145e355e8b4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4d701622f0b9`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4d701622f0b9d48abef6a55f6b3e21e556e314f4`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/_index.md` after a documentation change made on 2022-09-28 ("Clarify API version stability and guidelines").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
4. **Uncertain** — reviewers disagreed; do not count either way (2):
   - `existing_knowledge_base/concepts/overview/kubernetes-api.md`
   - `existing_knowledge_base/reference/using-api/deprecation-policy.md`

Machine-readable version: `expected.json`.

