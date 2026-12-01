# Incoming document `syn-ffe9b2b86626adaa-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubeadm certificates are stored by default in /etc/kubernetes/pki.
- Value in the knowledge base: `/etc/kubernetes/pki`
- Value in this document: `/etc/kubernetes/certs`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate the necessary certificates", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#p3`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
   - `existing_knowledge_base/setup/best-practices/certificates.md`
     - section "where certificates are stored", block p1  (`content/en/docs/setup/best-practices/certificates.md#where-certificates-are-stored#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

