# Incoming document `k8s-81c9fa111d07a0193983d0f46853a5d90016f6ee-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4135f1ec3ebc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4135f1ec3ebc4b223a7f218c80a7eecb9b3fb4e6`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2022-06-25 ("Update 'Install kubeadm/kubectl' page to turn off YUM's `repo_gpgcheck`").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install using native package management"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management`)
     - section "install kubectl on linux > install using native package management", block p2  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

