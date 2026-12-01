# Incoming document `syn-2942479a8a6ccbc2-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The externalIPs field of a Service is managed independently of the configuration and updated by the system or cloud.
- Value in the knowledge base: `externalIPs field is managed independently from the configuration`
- Value in this document: `externalIPs field is managed through the configuration file`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/manage-kubernetes-objects/synthetic-2942479a8a6ccbc2-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/overview/working-with-objects/object-management.md`
     - section "imperative object configuration", block p3  (`content/en/docs/concepts/overview/working-with-objects/object-management.md#imperative-object-configuration#p3`)
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/imperative-config.md`
     - section "how to update objects", block p1  (`content/en/docs/tasks/manage-kubernetes-objects/imperative-config.md#how-to-update-objects#p1`)
3. `existing_knowledge_base/tasks/manage-kubernetes-objects/synthetic-2942479a8a6ccbc2-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

