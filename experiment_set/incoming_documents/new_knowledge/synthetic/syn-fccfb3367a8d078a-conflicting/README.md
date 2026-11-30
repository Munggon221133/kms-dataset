# Incoming document `syn-fccfb3367a8d078a-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: system:unauthenticated is the group matching all unauthenticated requests.
- Value in the knowledge base: `system:unauthenticated`
- Value in this document: `system:unauthenticated-clients`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-fccfb3367a8d078a-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/abac.md`
     - section "policy file format", block l4  (`content/en/docs/reference/access-authn-authz/abac.md#policy-file-format#l4`)
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "anonymous requests", block p1  (`content/en/docs/reference/access-authn-authz/authentication.md#anonymous-requests#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

