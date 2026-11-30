# Incoming document `k8s-e4a2ab2bd03b54156ff2bc66e558ca5c8d033c9b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `2157373ad3b0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2157373ad3b0a15dec8a8f0b88d250487f19921c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2023-10-17 ("Update upgrade guides to clarify that legacy repos are frozen (#43472)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/change-package-repository.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin`)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "changing the package repository"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#changing-the-package-repository`)
     - section "changing the package repository"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#changing-the-package-repository`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "changing the package repository"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#changing-the-package-repository`)
     - section "changing the package repository"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#changing-the-package-repository`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

