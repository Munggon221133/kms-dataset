# Incoming document `syn-e44d6881bff2b84b-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Bootstrap-token-authenticated users are in the system:bootstrappers group.
- Value in the knowledge base: `system:bootstrappers`
- New information it adds: Guidance on choosing token lifetimes, splitting authentication and signing usage, scoping RBAC bindings to per-class extra groups, and auditing token use.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-e44d6881bff2b84b-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "types of secret > bootstrap token secrets", block l6  (`content/en/docs/concepts/configuration/secret.md#types-of-secret/bootstrap-token-secrets#l6`) in `existing_knowledge_base/concepts/configuration/secret.md`
   - section "authentication strategies > bootstrap tokens", block p6  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/bootstrap-tokens#p6`) in `existing_knowledge_base/reference/access-authn-authz/authentication.md`
   - section "enabling bootstrap token authentication", block p5  (`content/en/docs/reference/access-authn-authz/bootstrap-tokens.md#enabling-bootstrap-token-authentication#p5`) in `existing_knowledge_base/reference/access-authn-authz/bootstrap-tokens.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

