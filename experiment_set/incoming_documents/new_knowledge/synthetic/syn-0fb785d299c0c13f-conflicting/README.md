# Incoming document `syn-0fb785d299c0c13f-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubeconfig field holding the cluster CA data is `certificate-authority-data`.
- Value in the knowledge base: `certificate-authority-data`
- Value in this document: `ca-bundle-data`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/tls/synthetic-0fb785d299c0c13f-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
     - section "define clusters users and contexts", block p17  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#define-clusters-users-and-contexts#p17`)
   - `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

