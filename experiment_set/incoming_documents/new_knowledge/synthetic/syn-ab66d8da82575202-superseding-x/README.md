# Incoming document `syn-ab66d8da82575202-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: CustomResourceDefinition defaulting (OpenAPI v3.0 default keyword) is GA since Kubernetes 1.17.
- Value in the knowledge base: `1.17`
- Value in this document: `1.19`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/extend-kubernetes/synthetic-ab66d8da82575202-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
     - section "choosing a method for adding custom resources > advanced features and flexibility", block t2  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#choosing-a-method-for-adding-custom-resources/advanced-features-and-flexibility#t2`)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
     - section "advanced topics > validation", block p4  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#advanced-topics/validation#p4`)
3. `existing_knowledge_base/concepts/extend-kubernetes/synthetic-ab66d8da82575202-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

