# Incoming document `syn-fccfb3367a8d078a-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: system:unauthenticated is the group matching all unauthenticated requests.
- Value in the knowledge base: `system:unauthenticated`
- New information it adds: Explains how to audit anonymous access: the system:anonymous user, testing with curl and impersonated can-i, finding bindings, audit log filtering, and reducing exposure.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-fccfb3367a8d078a-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "policy file format", block l4  (`content/en/docs/reference/access-authn-authz/abac.md#policy-file-format#l4`) in `existing_knowledge_base/reference/access-authn-authz/abac.md`
   - section "anonymous requests", block p1  (`content/en/docs/reference/access-authn-authz/authentication.md#anonymous-requests#p1`) in `existing_knowledge_base/reference/access-authn-authz/authentication.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

