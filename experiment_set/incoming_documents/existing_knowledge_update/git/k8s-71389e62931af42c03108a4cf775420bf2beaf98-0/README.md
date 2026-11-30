# Incoming document `k8s-71389e62931af42c03108a4cf775420bf2beaf98-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `76429c1a6646`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 76429c1a6646cd5c06d9c13fff1c1a220647832e`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md` after a documentation change made on 2022-02-09 ("kubeadm: add missing guide for "kubeconfig user"").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-kubeconfig.md` (not in the T0 knowledge base; exists at this event's base commit)
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`

Machine-readable version: `expected.json`.

