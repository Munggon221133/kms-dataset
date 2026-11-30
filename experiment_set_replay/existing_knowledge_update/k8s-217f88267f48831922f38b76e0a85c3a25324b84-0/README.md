# Incoming document `k8s-217f88267f48831922f38b76e0a85c3a25324b84-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b6959e0f6cab`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b6959e0f6cab790b5d5c9c82e3c44bafd70f9f1e`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md` after a documentation change made on 2024-02-15 ("Use sudo for elevated permissions while upgrading clusters using kubeadm").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

