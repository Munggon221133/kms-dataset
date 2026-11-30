# Incoming document `k8s-49f81c3dd1c021ddd167fe5ec6da4d91b71fe243-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `bdac65a89c58`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha bdac65a89c5894e347bc0a34443274a57c68a423`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md` after a documentation change made on 2025-09-16 ("Added examples for DNF5").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "installing kubeadm kubelet and kubectl"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl`)
     - section "installing kubeadm kubelet and kubectl", block l16  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl#l16`)
     - section "installing kubeadm kubelet and kubectl"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "upgrading worker nodes > upgrade kubeadm"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm`)
     - section "upgrading worker nodes > upgrade kubelet and kubectl"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kubectl`)
     - section "upgrading worker nodes > upgrade kubelet and kubectl", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kubectl#l1`)
     - section "upgrading worker nodes > upgrade kubeadm"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

