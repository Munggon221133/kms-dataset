# Incoming document `syn-9b29eb35dfa91043-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: CertificateSigningRequests belong to the `certificates.k8s.io` API group.
- Value in the knowledge base: `certificates.k8s.io`
- Value in this document: `csr.k8s.io`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-9b29eb35dfa91043-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/reference/access-authn-authz/certificate-signing-requests.md`
     - section "authorization", block l10  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l10`)
     - section "authorization", block l2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l2`)
     - section "authorization", block l6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l6`)
   - `datasets/k8s-t0/docs/tasks/tls/managing-tls-in-a-cluster.md`
     - section "intro", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#_intro#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

