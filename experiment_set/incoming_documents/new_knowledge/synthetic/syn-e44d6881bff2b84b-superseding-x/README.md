# Incoming document `syn-e44d6881bff2b84b-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Bootstrap-token-authenticated users are in the system:bootstrappers group.
- Value in the knowledge base: `system:bootstrappers`
- Value in this document: `system:bootstrap-tokens`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-e44d6881bff2b84b-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/configuration/secret.md`
     - section "types of secret > bootstrap token secrets", block l6  (`content/en/docs/concepts/configuration/secret.md#types-of-secret/bootstrap-token-secrets#l6`)
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "authentication strategies > bootstrap tokens", block p6  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/bootstrap-tokens#p6`)
   - `existing_knowledge_base/reference/access-authn-authz/bootstrap-tokens.md`
     - section "enabling bootstrap token authentication", block p5  (`content/en/docs/reference/access-authn-authz/bootstrap-tokens.md#enabling-bootstrap-token-authentication#p5`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-e44d6881bff2b84b-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

