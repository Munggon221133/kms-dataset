# Incoming document `syn-3a9f1f9e7232f15f-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Each ConfigMap or Secret to use must be referred to in .spec.volumes, with one entry needed per object.
- Value in the knowledge base: `.spec.volumes`
- Value in this document: `.spec.configSources`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-3a9f1f9e7232f15f-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/configmap.md`
     - section "using configmaps > using configmaps as files from a pod", block p5  (`content/en/docs/concepts/configuration/configmap.md#using-configmaps/using-configmaps-as-files-from-a-pod#p5`)
     - section "using configmaps > using configmaps as files from a pod", block p6  (`content/en/docs/concepts/configuration/configmap.md#using-configmaps/using-configmaps-as-files-from-a-pod#p6`)
   - `existing_knowledge_base/concepts/configuration/secret.md`
     - section "using secrets > using secrets as files from a pod", block p5  (`content/en/docs/concepts/configuration/secret.md#using-secrets/using-secrets-as-files-from-a-pod#p5`)
     - section "using secrets > using secrets as files from a pod", block p6  (`content/en/docs/concepts/configuration/secret.md#using-secrets/using-secrets-as-files-from-a-pod#p6`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

