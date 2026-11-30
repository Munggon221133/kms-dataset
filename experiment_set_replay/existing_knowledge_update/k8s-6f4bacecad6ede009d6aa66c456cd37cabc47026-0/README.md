# Incoming document `k8s-6f4bacecad6ede009d6aa66c456cd37cabc47026-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `cd278602eebe`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cd278602eebe3419eefdc2dcb696937c6b659dba`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-runasusername.md` after a documentation change made on 2026-04-07 ("Fix typos in docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/overview/working-with-objects/storage-version.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`

Machine-readable version: `expected.json`.

