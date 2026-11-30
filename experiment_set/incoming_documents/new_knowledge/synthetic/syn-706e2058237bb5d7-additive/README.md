# Incoming document `syn-706e2058237bb5d7-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: CustomResourceDefinition validation schemas use OpenAPI v3.0.
- Value in the knowledge base: `OpenAPI v3.0`
- New information it adds: Gives schema design guidance: per-version schemas, validation keywords, preserving unknown fields, list-type merge markers for server-side apply, defaults and dry-run testing.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/synthetic-706e2058237bb5d7-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "choosing a method for adding custom resources > advanced features and flexibility", block t2  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#choosing-a-method-for-adding-custom-resources/advanced-features-and-flexibility#t2`) in `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
   - section "specifying a structural schema", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#p1`) in `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
   - section "specifying a structural schema", block p3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#p3`) in `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

