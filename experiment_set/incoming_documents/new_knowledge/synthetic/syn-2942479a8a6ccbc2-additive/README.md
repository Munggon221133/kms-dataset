# Incoming document `syn-2942479a8a6ccbc2-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The externalIPs field of a Service is managed independently of the configuration and updated by the system or cloud.
- Value in the knowledge base: `externalIPs field is managed independently from the configuration`
- New information it adds: Shows how to compare a configuration file with the live object (kubectl diff), export live state, read single fields with JSONPath and patch instead of replace.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/manage-kubernetes-objects/synthetic-2942479a8a6ccbc2-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "imperative object configuration", block p3  (`content/en/docs/concepts/overview/working-with-objects/object-management.md#imperative-object-configuration#p3`) in `existing_knowledge_base/concepts/overview/working-with-objects/object-management.md`
   - section "how to update objects", block p1  (`content/en/docs/tasks/manage-kubernetes-objects/imperative-config.md#how-to-update-objects#p1`) in `existing_knowledge_base/tasks/manage-kubernetes-objects/imperative-config.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

