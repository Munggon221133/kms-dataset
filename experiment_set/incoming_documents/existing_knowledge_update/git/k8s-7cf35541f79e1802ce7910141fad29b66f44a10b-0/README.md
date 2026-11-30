# Incoming document `k8s-7cf35541f79e1802ce7910141fad29b66f44a10b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0); none of the involved pages changed between T0 and this event.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/style/hugo-shortcodes/index.md` after a documentation change made on 2021-01-13 ("add docs for version shortcodes").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
4. **Uncertain** — reviewers disagreed; do not count either way (3):
   - `existing_knowledge_base/concepts/architecture/nodes.md`
   - `existing_knowledge_base/concepts/configuration/secret.md`
   - `existing_knowledge_base/reference/using-api/server-side-apply.md`

Machine-readable version: `expected.json`.

