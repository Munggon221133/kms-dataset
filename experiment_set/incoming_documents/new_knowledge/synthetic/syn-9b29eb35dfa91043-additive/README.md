# Incoming document `syn-9b29eb35dfa91043-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: CertificateSigningRequests belong to the `certificates.k8s.io` API group.
- Value in the knowledge base: `certificates.k8s.io`
- New information it adds: Explains how to audit CertificateSigningRequest activity with an audit policy, which audit fields to review, and how to troubleshoot stalled or rejected requests.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-9b29eb35dfa91043-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "authorization", block l10  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l10`) in `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
   - section "authorization", block l2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l2`) in `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
   - section "authorization", block l6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l6`) in `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
   - section "intro", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#_intro#p1`) in `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

