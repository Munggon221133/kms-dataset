# Incoming document `syn-18a0ad3536c0c227-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The Kubernetes cluster CA private key is stored in the file `ca.key`.
- Value in the knowledge base: `ca.key`
- New information it adds: Operational guidance for protecting, backing up, verifying and restoring the cluster CA private key and PKI directory, including permission settings and a certificate/key match check.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-18a0ad3536c0c227-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "constants and well known values and paths", block l3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#constants-and-well-known-values-and-paths#l3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "kubeadm init workflow internal design > generate the necessary certificates", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "kubeadm init workflow internal design > generate the necessary certificates", block l5  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#l5`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "external ca mode", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#external-ca-mode#p1`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
   - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`) in `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

