# Incoming document `syn-43171730a3d71b85-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Kubeconfig user client keys are stored in the `client-key-data` field.
- Value in the knowledge base: `client-key-data`
- New information it adds: Shows how to compare embedded data fields with file-path fields, check certificate expiry, verify that key and certificate match, and convert between embedded and file-referenced credentials.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/tls/synthetic-43171730a3d71b85-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "define clusters users and contexts", block p17  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#define-clusters-users-and-contexts#p17`) in `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
   - section "check certificate expiration", block p9  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#check-certificate-expiration#p9`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
   - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`) in `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

