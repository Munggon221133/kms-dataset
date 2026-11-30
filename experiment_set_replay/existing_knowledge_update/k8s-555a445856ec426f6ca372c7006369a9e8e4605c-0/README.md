# Incoming document `k8s-555a445856ec426f6ca372c7006369a9e8e4605c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0db9d2f94cfe`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0db9d2f94cfe5291b273e817cbf3844983600d38`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/adding-windows-nodes.md` after a documentation change made on 2024-09-16 ("Emphasize that some kubeadm node setup commands run on control plane").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/adding-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "adding linux worker nodes > additional information for kubeadm join"  (`content/en/docs/tasks/administer-cluster/kubeadm/adding-linux-nodes.md#adding-linux-worker-nodes/additional-information-for-kubeadm-join`)
     - section "adding linux worker nodes > additional information for kubeadm join", block c3  (`content/en/docs/tasks/administer-cluster/kubeadm/adding-linux-nodes.md#adding-linux-worker-nodes/additional-information-for-kubeadm-join#c3`)
     - section "adding linux worker nodes > additional information for kubeadm join", block c7  (`content/en/docs/tasks/administer-cluster/kubeadm/adding-linux-nodes.md#adding-linux-worker-nodes/additional-information-for-kubeadm-join#c7`)
     - section "adding linux worker nodes > additional information for kubeadm join", block c11  (`content/en/docs/tasks/administer-cluster/kubeadm/adding-linux-nodes.md#adding-linux-worker-nodes/additional-information-for-kubeadm-join#c11`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

