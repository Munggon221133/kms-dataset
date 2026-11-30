# Incoming document `k8s-0d92c72b01afbe2bbfa47515df192ea2e4290562-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `c0726816818f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c0726816818f20c9faad79ee1fe2fed6f52a24a3`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-03-30 ("Add page about upgrading Linux nodes").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "upgrade worker nodes"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes`)
     - section "upgrade worker nodes > upgrade kubeadm"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/upgrade-kubeadm`)
     - section "upgrade worker nodes > upgrade kubeadm", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/upgrade-kubeadm#l1`)
     - section "upgrade worker nodes > call kubeadm upgrade"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/call-kubeadm-upgrade`)
     - section "upgrade worker nodes > call kubeadm upgrade", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/call-kubeadm-upgrade#l1`)
     - section "upgrade worker nodes > drain the node"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/drain-the-node`)
     - section "upgrade worker nodes > drain the node", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/drain-the-node#l1`)
     - section "upgrade worker nodes > upgrade kubelet and kubectl"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/upgrade-kubelet-and-kubectl`)
     - section "upgrade worker nodes > upgrade kubelet and kubectl", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/upgrade-kubelet-and-kubectl#l1`)
     - section "upgrade worker nodes > uncordon the node"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/uncordon-the-node`)
     - section "upgrade worker nodes > uncordon the node", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes/uncordon-the-node#l1`)
     - section "upgrade worker nodes"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrade-worker-nodes`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md`
     - section ""  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

