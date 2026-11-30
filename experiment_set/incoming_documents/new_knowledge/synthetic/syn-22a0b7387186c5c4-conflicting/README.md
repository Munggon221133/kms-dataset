# Incoming document `syn-22a0b7387186c5c4-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
- Value in the knowledge base: `v1.18`
- Value in this document: `kube-dns usage with kubeadm is supported with no planned removal (no deprecation)`
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-22a0b7387186c5c4-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init-phase.md`
     - section "kubeadm init phase addon", block p6  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init-phase.md#kubeadm-init-phase-addon#p6`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

