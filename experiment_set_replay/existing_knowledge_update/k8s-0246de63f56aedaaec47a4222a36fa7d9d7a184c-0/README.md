# Incoming document `k8s-0246de63f56aedaaec47a4222a36fa7d9d7a184c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0debd148bf67`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0debd148bf67b02db08cfe143c59c2077990560a`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volume-health-monitoring.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-06-01 ("tweak line wrappings in concepts/storage/").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/storage/volume-pvc-datasource.md`
   - `existing_knowledge_base/concepts/storage/volume-snapshot-classes.md`

Machine-readable version: `expected.json`.

