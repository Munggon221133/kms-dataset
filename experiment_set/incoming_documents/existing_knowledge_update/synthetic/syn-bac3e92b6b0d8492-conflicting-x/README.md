# Incoming document `syn-bac3e92b6b0d8492-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kube-dns usage with kubeadm is deprecated as of Kubernetes 1.18 and will be removed in a future release.
- Value in the knowledge base: `1.18`
- Value in this document: `1.19`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/coredns.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > install addons > dns", block l1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/install-addons/dns#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

