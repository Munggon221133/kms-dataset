# Incoming document `k8s-81c9fa111d07a0193983d0f46853a5d90016f6ee-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4135f1ec3ebc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4135f1ec3ebc4b223a7f218c80a7eecb9b3fb4e6`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2022-06-25 ("Update 'Install kubeadm/kubectl' page to turn off YUM's `repo_gpgcheck`").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

