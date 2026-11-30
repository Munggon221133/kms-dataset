# Incoming document `syn-66090ce06055ec95-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubeadm certificate directory is configurable using the --cert-dir flag.
- Value in the knowledge base: `--cert-dir`
- Value in this document: `--pki-path`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-66090ce06055ec95-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate the necessary certificates", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#p3`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "using custom certificates", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#using-custom-certificates#p2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

