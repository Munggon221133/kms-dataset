# Incoming document `k8s-a9725c114935dac13d782e715b6d0ab4800954af-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `61dec985d325`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 61dec985d32546798105a8419db8b0ff8d96c9de`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-07-08 ("Fix wrong code highlighting for kubectl install on Linux (#40437)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

