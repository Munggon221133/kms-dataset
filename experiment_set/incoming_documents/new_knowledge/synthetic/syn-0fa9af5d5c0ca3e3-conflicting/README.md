# Incoming document `syn-0fa9af5d5c0ca3e3-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Approving certificate requests requires permission for the `approve` verb on the `signers` resource in the `certificates.k8s.io` group.
- Value in the knowledge base: ``approve``
- Value in this document: ``grant``
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-0fa9af5d5c0ca3e3-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > certificateapproval", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/certificateapproval#p1`)
   - `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
     - section "authorization", block l6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l6`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

