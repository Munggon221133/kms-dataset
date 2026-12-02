# Incoming document `syn-3f48fe82251b0a65-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The API server serves its OpenAPI spec at /openapi/v2.
- Value in the knowledge base: `/openapi/v2`
- Value in this document: `/openapi/spec`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/concepts/overview/synthetic-3f48fe82251b0a65-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/overview/kubernetes-api.md`
     - section "openapi specification", block p2  (`content/en/docs/concepts/overview/kubernetes-api.md#openapi-specification#p2`)
   - `datasets/k8s-t0/docs/reference/access-authn-authz/abac.md`
     - section "kubectl", block p1  (`content/en/docs/reference/access-authn-authz/abac.md#kubectl#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

