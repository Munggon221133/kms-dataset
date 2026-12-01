# Incoming document `syn-ffe9b2b86626adaa-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubeadm certificates are stored by default in /etc/kubernetes/pki.
- Value in the knowledge base: `/etc/kubernetes/pki`
- Value in this document: `/etc/kubernetes/certs`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-ffe9b2b86626adaa-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (4)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate the necessary certificates", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#p3`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
   - `existing_knowledge_base/setup/best-practices/certificates.md`
     - section "where certificates are stored", block p1  (`content/en/docs/setup/best-practices/certificates.md#where-certificates-are-stored#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "renew certificates with external ca > create certificate signing requests csr", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-external-ca/create-certificate-signing-requests-csr#p2`)
     - section "renew certificates with external ca > create certificate signing requests csr", block p6  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-external-ca/create-certificate-signing-requests-csr#p6`)
     - section "using custom certificates", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#using-custom-certificates#p2`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-ffe9b2b86626adaa-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

