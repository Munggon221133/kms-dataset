# Incoming document `syn-2942479a8a6ccbc2-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The externalIPs field of a Service is managed independently of the configuration and updated by the system or cloud.
- Value in the knowledge base: `externalIPs field is managed independently from the configuration`
- Value in this document: `externalIPs field is managed through the configuration file; the cluster never modifies it`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/manage-kubernetes-objects/synthetic-2942479a8a6ccbc2-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/overview/working-with-objects/object-management.md`
     - section "imperative object configuration", block p3  (`content/en/docs/concepts/overview/working-with-objects/object-management.md#imperative-object-configuration#p3`)
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/imperative-config.md`
     - section "how to update objects", block p1  (`content/en/docs/tasks/manage-kubernetes-objects/imperative-config.md#how-to-update-objects#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

