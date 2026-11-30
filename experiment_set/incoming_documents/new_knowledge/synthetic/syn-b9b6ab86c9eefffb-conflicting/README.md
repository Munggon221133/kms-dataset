# Incoming document `syn-b9b6ab86c9eefffb-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The pod CIDR is set by passing the --pod-network-cidr flag to kubeadm.
- Value in the knowledge base: `--pod-network-cidr`
- Value in this document: `--cluster-pod-subnet`
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-b9b6ab86c9eefffb-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "instructions > initializing your control plane node", block l2  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/initializing-your-control-plane-node#l2`)
     - section "instructions > installing a pod network add on", block l3  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/installing-a-pod-network-add-on#l3`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
     - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

