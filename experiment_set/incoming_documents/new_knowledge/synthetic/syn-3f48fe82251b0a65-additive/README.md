# Incoming document `syn-3f48fe82251b0a65-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The API server serves its OpenAPI spec at /openapi/v2.
- Value in the knowledge base: `/openapi/v2`
- New information it adds: Describes ETag-based caching with If-None-Match, protobuf serialization via the Accept header, kubectl get --raw usage and how CRD and aggregated schemas appear in the /openapi/v2 document.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/synthetic-3f48fe82251b0a65-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "openapi specification", block p2  (`content/en/docs/concepts/overview/kubernetes-api.md#openapi-specification#p2`) in `existing_knowledge_base/concepts/overview/kubernetes-api.md`
   - section "kubectl", block p1  (`content/en/docs/reference/access-authn-authz/abac.md#kubectl#p1`) in `existing_knowledge_base/reference/access-authn-authz/abac.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

