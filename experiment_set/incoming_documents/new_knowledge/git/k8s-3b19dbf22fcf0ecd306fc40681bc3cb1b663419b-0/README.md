# Incoming document `k8s-3b19dbf22fcf0ecd306fc40681bc3cb1b663419b-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `f764ec7338a1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f764ec7338a168248e31f0ebf854b1a4055365cc`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-reconfigure.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-04-08 ("kubeadm: add task page for cluster reconf").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/control-plane-flags.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`

Machine-readable version: `expected.json`.

