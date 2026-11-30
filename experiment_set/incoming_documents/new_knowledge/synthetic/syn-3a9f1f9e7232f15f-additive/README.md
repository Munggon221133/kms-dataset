# Incoming document `syn-3a9f1f9e7232f15f-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Each ConfigMap or Secret to use must be referred to in .spec.volumes, with one entry needed per object.
- Value in the knowledge base: `.spec.volumes`
- New information it adds: Describes partial key mounts with items, optional references, file modes, subPath update caveats, size limits and immutable objects for ConfigMap and Secret volumes.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-3a9f1f9e7232f15f-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "using configmaps > using configmaps as files from a pod", block p5  (`content/en/docs/concepts/configuration/configmap.md#using-configmaps/using-configmaps-as-files-from-a-pod#p5`) in `existing_knowledge_base/concepts/configuration/configmap.md`
   - section "using configmaps > using configmaps as files from a pod", block p6  (`content/en/docs/concepts/configuration/configmap.md#using-configmaps/using-configmaps-as-files-from-a-pod#p6`) in `existing_knowledge_base/concepts/configuration/configmap.md`
   - section "using secrets > using secrets as files from a pod", block p5  (`content/en/docs/concepts/configuration/secret.md#using-secrets/using-secrets-as-files-from-a-pod#p5`) in `existing_knowledge_base/concepts/configuration/secret.md`
   - section "using secrets > using secrets as files from a pod", block p6  (`content/en/docs/concepts/configuration/secret.md#using-secrets/using-secrets-as-files-from-a-pod#p6`) in `existing_knowledge_base/concepts/configuration/secret.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

