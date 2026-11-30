# Incoming document `k8s-a3fa41cb55094b623886c9778f5d22182b9d3db8-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ff1d27b99edf`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ff1d27b99edf4eb2db719cd98b652d8517a06513`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/review/reviewing-prs.md` after a documentation change made on 2026-11-08 ("fix: Fix broken links and anchors in contributor documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/contribute/blog/buddying.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/contribute/docs.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/contribute/review/for-approvers.md`

Machine-readable version: `expected.json`.

