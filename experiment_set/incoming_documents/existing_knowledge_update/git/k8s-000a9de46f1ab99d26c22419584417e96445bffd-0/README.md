# Incoming document `k8s-000a9de46f1ab99d26c22419584417e96445bffd-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `2b46eef739ca`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2b46eef739ca3deb6213bbe0b3c76458eb622983`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/projected-volumes.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-11-20 ("storage: Minor fixes to Windows projected volumes").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/storage/volumes.md`

Machine-readable version: `expected.json`.

