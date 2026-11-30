# Incoming document `k8s-217f88267f48831922f38b76e0a85c3a25324b84-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b6959e0f6cab`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b6959e0f6cab790b5d5c9c82e3c44bafd70f9f1e`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md` after a documentation change made on 2024-02-15 ("Use sudo for elevated permissions while upgrading clusters using kubeadm").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "upgrading worker nodes > upgrade kubeadm"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm`)
     - section "upgrading worker nodes > upgrade kubeadm", block c2  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm#c2`)
     - section "upgrading worker nodes > upgrade kubeadm", block c3  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm#c3`)
     - section "upgrading worker nodes > upgrade kubelet and kubectl"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kubectl`)
     - section "upgrading worker nodes > upgrade kubelet and kubectl", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kubectl#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

