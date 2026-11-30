# Incoming document `k8s-84b4133233e8b8af037c6fa55d714389fac912b7-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d5271aaffa42`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d5271aaffa4258c4b75c60fe861b10bc02590ce2`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/validating-admission-policy.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-09-09 ("Add CEL Playground link").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`

Machine-readable version: `expected.json`.

