# Incoming document `syn-0050879d88b95c30-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The --kubernetes-version flag sets the Kubernetes version used by kubeadm.
- Value in the knowledge base: `--kubernetes-version`
- Value in this document: `--k8s-release`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/reference/setup-tools/synthetic-0050879d88b95c30-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using custom images", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images#p4`)
   - `datasets/k8s-t0/docs/setup/production-environment/tools/kubeadm/high-availability.md`
     - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

