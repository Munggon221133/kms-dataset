# Incoming document `k8s-f80c848db3f30076ac5d316403ff1c5b0372a7bb-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a7109292de58`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a7109292de586650285795f0d1d58da663af80a8`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-02-16 ("Updated node roles in docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/architecture/nodes.md`

Machine-readable version: `expected.json`.

