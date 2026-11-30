# Incoming document `k8s-6433730034de32cadec1e0ece563173e1c534c6f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ee147d328185`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ee147d328185e878c723741507385ed1fdb611a1`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/swap-memory-management.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-09-16 ("Redo swap docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/configuration/provision-swap-memory.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install a swap enabled cluster with kubeadm > set up kubelet configuration"  (`content/en/docs/tutorials/configuration/provision-swap-memory.md#install-a-swap-enabled-cluster-with-kubeadm/set-up-kubelet-configuration`)
     - section "install a swap enabled cluster with kubeadm > set up kubelet configuration", block p1  (`content/en/docs/tutorials/configuration/provision-swap-memory.md#install-a-swap-enabled-cluster-with-kubeadm/set-up-kubelet-configuration#p1`)
     - section "install a swap enabled cluster with kubeadm > set up kubelet configuration", block p3  (`content/en/docs/tutorials/configuration/provision-swap-memory.md#install-a-swap-enabled-cluster-with-kubeadm/set-up-kubelet-configuration#p3`)
     - section "install a swap enabled cluster with kubeadm > set up kubelet configuration"  (`content/en/docs/tutorials/configuration/provision-swap-memory.md#install-a-swap-enabled-cluster-with-kubeadm/set-up-kubelet-configuration`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/_index.md`
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/node/swap-behavior.md`

Machine-readable version: `expected.json`.

