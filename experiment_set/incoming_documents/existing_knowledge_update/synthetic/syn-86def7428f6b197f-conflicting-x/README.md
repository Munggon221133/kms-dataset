# Incoming document `syn-86def7428f6b197f-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubeadm bootstrap tokens expire after 24 hours by default.
- Value in the knowledge base: `24 hours`
- Value in this document: `48 hours`
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > configure tls bootstrapping for node joining > create a bootstrap token", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/configure-tls-bootstrapping-for-node-joining/create-a-bootstrap-token#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

