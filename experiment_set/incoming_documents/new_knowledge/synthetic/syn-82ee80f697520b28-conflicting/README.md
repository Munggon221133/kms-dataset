# Incoming document `syn-82ee80f697520b28-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Use envFrom to define all of a Secret's or ConfigMap's data as container environment variables.
- Value in the knowledge base: `envFrom`
- Value in this document: `envSource`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/configure-pod-container/synthetic-82ee80f697520b28-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/secret.md`
     - section "use cases > use case as container environment variables", block p5  (`content/en/docs/concepts/configuration/secret.md#use-cases/use-case-as-container-environment-variables#p5`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "configure all key value pairs in a configmap as container environment variables", block l4  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#configure-all-key-value-pairs-in-a-configmap-as-container-environment-variables#l4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

