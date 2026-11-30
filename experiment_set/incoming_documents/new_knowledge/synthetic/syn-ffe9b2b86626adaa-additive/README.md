# Incoming document `syn-ffe9b2b86626adaa-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubeadm certificates are stored by default in /etc/kubernetes/pki.
- Value in the knowledge base: `/etc/kubernetes/pki`
- New information it adds: Describes how to back up, verify and restore the kubeadm certificate directory and kubeconfig files, including what to do if a custom cert directory is used.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-ffe9b2b86626adaa-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > generate the necessary certificates", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#p3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "where certificates are stored", block p1  (`content/en/docs/setup/best-practices/certificates.md#where-certificates-are-stored#p1`) in `existing_knowledge_base/setup/best-practices/certificates.md`
   - section "renew certificates with external ca > create certificate signing requests csr", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-external-ca/create-certificate-signing-requests-csr#p2`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
   - section "renew certificates with external ca > create certificate signing requests csr", block p6  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-external-ca/create-certificate-signing-requests-csr#p6`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
   - section "using custom certificates", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#using-custom-certificates#p2`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

