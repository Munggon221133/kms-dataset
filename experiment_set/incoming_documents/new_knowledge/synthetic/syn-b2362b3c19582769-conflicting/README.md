# Incoming document `syn-b2362b3c19582769-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The --upload-certs flag on kubeadm init uploads control plane certificates for sharing.
- Value in the knowledge base: `--upload-certs`
- Value in this document: `--share-certs`
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-b2362b3c19582769-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "uploading control plane certificates to the cluster", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
     - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

