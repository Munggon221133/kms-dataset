# Incoming document `k8s-5cc2a00a7ad0f2ba1cfbfcafa0958f9dfa7c93a0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `47f1f7876fe4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 47f1f7876fe40814085c8674c1e87f8eb9f12fa9`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md` after a documentation change made on 2024-10-16 ("Tweak and clean up four kubeadm files").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (3):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/ha-topology.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`

Machine-readable version: `expected.json`.

