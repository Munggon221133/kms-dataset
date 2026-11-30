# Incoming document `k8s-a3f619911147c56116421dfff7badacdbb54d5c2-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6fae97ee9fe7`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6fae97ee9fe7dedaef6803a6c25b234a42024333`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2021-02-01 ("kubeadm: Add backticks and mention Flatcar").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`

Machine-readable version: `expected.json`.

