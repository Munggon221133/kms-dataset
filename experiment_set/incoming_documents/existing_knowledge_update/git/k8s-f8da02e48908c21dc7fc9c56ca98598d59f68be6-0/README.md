# Incoming document `k8s-f8da02e48908c21dc7fc9c56ca98598d59f68be6-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `43742e89bdd0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 43742e89bdd0218b0f0b451be1c7c928ce1f9c89`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2023-10-10 ("Remove instructions for legacy package repos").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/change-package-repository.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#_intro#p1`)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin#p1`)
     - section "before you begin > verifying if the kubernetes package repositories are used"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used`)
     - section "before you begin > verifying if the kubernetes package repositories are used", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used#p1`)
     - section "before you begin > verifying if the kubernetes package repositories are used", block p6  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used#p6`)
     - section "before you begin > verifying if the kubernetes package repositories are used", block p11  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used#p11`)
     - section "before you begin > verifying if the kubernetes package repositories are used", block p16  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used#p16`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "changing the package repository"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#changing-the-package-repository`)
     - section "changing the package repository", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#changing-the-package-repository#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "changing the package repository"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#changing-the-package-repository`)
     - section "changing the package repository", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#changing-the-package-repository#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

