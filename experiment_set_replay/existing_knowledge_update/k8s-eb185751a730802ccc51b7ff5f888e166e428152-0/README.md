# Incoming document `k8s-eb185751a730802ccc51b7ff5f888e166e428152-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `1423758ac7de`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 1423758ac7deb548c6565099f7b657959eba37fe`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/policy/pid-limiting.md` after a documentation change made on 2023-11-18 ("Fix some typos in [en] docs.").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/security/multi-tenancy.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

