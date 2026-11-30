# Incoming document `k8s-506ee6ff68a6ed18e4035156bdc919eb6512a137-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `fa8b7be065ec`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha fa8b7be065ecee3c46afd54db3a44a71c7460073`.  
**Split:** dev  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/dual-stack-support.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-07-15 ("Kubeadm config reference").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using kubeadm init with a configuration file"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-kubeadm-init-with-a-configuration-file`)
     - section "using kubeadm init with a configuration file", block p5  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-kubeadm-init-with-a-configuration-file#p5`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (6):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init-phase.md`
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/control-plane-flags.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`

Machine-readable version: `expected.json`.

