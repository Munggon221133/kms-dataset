# Incoming document `k8s-2392759563f4e5cf14e6752cfb41af0f9b847a6b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b3538b015a63`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b3538b015a63f00a2b58b3493240fbd4a8b09b85`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/statefulset.md` after a documentation change made on 2024-04-23 ("Added line to StatefulSet documentation clarifying the need for a suitable pre-existing PersistentVolume.").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`

Machine-readable version: `expected.json`.

