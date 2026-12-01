# Incoming document `syn-706e2058237bb5d7-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: CustomResourceDefinition validation schemas use OpenAPI v3.0.
- Value in the knowledge base: `OpenAPI v3.0`
- Value in this document: `OpenAPI v2.0`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
     - section "specifying a structural schema", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#p1`)
     - section "specifying a structural schema", block p3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

