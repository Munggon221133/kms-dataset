# Incoming document `syn-6524498149807709-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The system:authenticated group matches/includes all authenticated users.
- Value in the knowledge base: `system:authenticated`
- New information it adds: Explains the other built-in groups, binding rules to groups in RBAC, testing group rules with kubectl auth can-i --as-group, and cautions about broad group bindings.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-6524498149807709-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "policy file format", block l4  (`content/en/docs/reference/access-authn-authz/abac.md#policy-file-format#l4`) in `existing_knowledge_base/reference/access-authn-authz/abac.md`
   - section "authentication strategies", block p7  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies#p7`) in `existing_knowledge_base/reference/access-authn-authz/authentication.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

