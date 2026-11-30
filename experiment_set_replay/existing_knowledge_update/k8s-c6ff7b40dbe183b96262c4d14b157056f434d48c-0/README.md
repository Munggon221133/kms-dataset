# Incoming document `k8s-c6ff7b40dbe183b96262c4d14b157056f434d48c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `7c342e527912`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 7c342e527912a97dbe4eebaeb5857468cb7e974b`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/garbage-collection.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-05-14 ("Cleanup page garbage-collection and nodes").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/architecture/nodes.md`

Machine-readable version: `expected.json`.

