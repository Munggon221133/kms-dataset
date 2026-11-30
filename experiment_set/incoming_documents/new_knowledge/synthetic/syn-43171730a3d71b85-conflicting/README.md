# Incoming document `syn-43171730a3d71b85-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Kubeconfig user client keys are stored in the `client-key-data` field.
- Value in the knowledge base: `client-key-data`
- Value in this document: `client-private-key-data`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/tls/synthetic-43171730a3d71b85-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
     - section "define clusters users and contexts", block p17  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#define-clusters-users-and-contexts#p17`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "check certificate expiration", block p9  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#check-certificate-expiration#p9`)
   - `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

