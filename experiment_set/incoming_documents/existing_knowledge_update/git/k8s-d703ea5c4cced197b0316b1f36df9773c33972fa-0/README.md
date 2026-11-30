# Incoming document `k8s-d703ea5c4cced197b0316b1f36df9773c33972fa-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `aa05b841abc3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha aa05b841abc3eb801d7a4f0f5994bb8277284cc2`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/logging.md` after a documentation change made on 2023-06-02 ("Removing redundant #selector in url and adding line-wrapping cleanup").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/concepts/architecture/garbage-collection.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/architecture/nodes.md`
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`

Machine-readable version: `expected.json`.

