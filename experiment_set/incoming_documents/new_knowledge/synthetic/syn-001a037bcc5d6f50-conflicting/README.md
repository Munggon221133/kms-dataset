# Incoming document `syn-001a037bcc5d6f50-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubeadm writes static Pod manifests to /etc/kubernetes/manifests.
- Value in the knowledge base: `/etc/kubernetes/manifests`
- Value in this document: `/etc/kubernetes/static-pods`
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-001a037bcc5d6f50-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "constants and well known values and paths", block l3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#constants-and-well-known-values-and-paths#l3`)
     - section "kubeadm init workflow internal design > generate static pod manifests for control plane components", block p1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-static-pod-manifests-for-control-plane-components#p1`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
     - section "using init phases with kubeadm", block p10  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p10`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

