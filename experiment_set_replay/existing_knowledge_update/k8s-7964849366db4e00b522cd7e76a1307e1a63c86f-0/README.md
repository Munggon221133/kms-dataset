# Incoming document `k8s-7964849366db4e00b522cd7e76a1307e1a63c86f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e8be72742162`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e8be727421623ad9aa0beaf32f52b8ae92091970`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md` after a documentation change made on 2022-05-30 ("Update link text to configure-pod-configmap.md").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/services-networking/network-policies.md`
   - `existing_knowledge_base/tutorials/configuration/configure-redis-using-configmap.md`

Machine-readable version: `expected.json`.

