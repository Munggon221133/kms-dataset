# Incoming document `k8s-926770351c839258ef021432401973c9cce65cff-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `849d689999af`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 849d689999aface7d6477e17d9be2676423160bf`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-10-09 ("Added instructions for SUSE-based distributions (#42913)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/change-package-repository.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin > verifying if the kubernetes package repositories are used"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used`)
     - section "before you begin > verifying if the kubernetes package repositories are used"  (`content/en/docs/tasks/administer-cluster/kubeadm/change-package-repository.md#before-you-begin/verifying-if-the-kubernetes-package-repositories-are-used`)

Machine-readable version: `expected.json`.

