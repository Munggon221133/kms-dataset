# Incoming document `k8s-0b8dc354cfba638f9cfaa6c14e1402f24f110978-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `8c47b00ab2b0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 8c47b00ab2b0db1a8ef0120c9dbb19fd7e701b29`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/storage-limits.md` after a documentation change made on 2026-06-14 ("Fix typos in manual documentation pages").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/concepts/cluster-administration/node-autoscaling.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/scheduling-eviction/podgroup-scheduling.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/workloads/workload-api/disruption-and-priority.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

