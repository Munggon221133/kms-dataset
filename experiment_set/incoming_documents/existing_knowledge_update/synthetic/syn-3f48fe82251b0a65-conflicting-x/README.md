# Incoming document `syn-3f48fe82251b0a65-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The API server serves its OpenAPI spec at /openapi/v2.
- Value in the knowledge base: `/openapi/v2`
- Value in this document: `/openapi/spec`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/kubernetes-api.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/abac.md`
     - section "kubectl", block p1  (`content/en/docs/reference/access-authn-authz/abac.md#kubectl#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

