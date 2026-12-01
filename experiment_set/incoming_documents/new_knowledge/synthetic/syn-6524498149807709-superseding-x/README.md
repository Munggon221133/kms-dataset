# Incoming document `syn-6524498149807709-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The system:authenticated group matches/includes all authenticated users.
- Value in the knowledge base: `system:authenticated`
- Value in this document: `system:all-authenticated`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-6524498149807709-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/abac.md`
     - section "policy file format", block l4  (`content/en/docs/reference/access-authn-authz/abac.md#policy-file-format#l4`)
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "authentication strategies", block p7  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies#p7`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-6524498149807709-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

