# Incoming document `syn-e44d6881bff2b84b-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Bootstrap-token-authenticated users are in the system:bootstrappers group.
- Value in the knowledge base: `system:bootstrappers`
- Value in this document: `system:bootstrap-users`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-e44d6881bff2b84b-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/secret.md`
     - section "types of secret > bootstrap token secrets", block l6  (`content/en/docs/concepts/configuration/secret.md#types-of-secret/bootstrap-token-secrets#l6`)
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "authentication strategies > bootstrap tokens", block p6  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/bootstrap-tokens#p6`)
   - `existing_knowledge_base/reference/access-authn-authz/bootstrap-tokens.md`
     - section "enabling bootstrap token authentication", block p5  (`content/en/docs/reference/access-authn-authz/bootstrap-tokens.md#enabling-bootstrap-token-authentication#p5`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

