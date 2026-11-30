# Incoming document `syn-b10e15aed55fb27d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Immutable ConfigMaps and Secrets are available/enabled by default since v1.19.
- Value in the knowledge base: `v1.19`
- New information it adds: Describes rollout patterns for configuration (versioned or content-hashed object names combined with immutable objects, and cleanup of old revisions).
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-b10e15aed55fb27d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "configmap object", block p4  (`content/en/docs/concepts/configuration/configmap.md#configmap-object#p4`) in `existing_knowledge_base/concepts/configuration/configmap.md`
   - section "immutable secrets", block p4  (`content/en/docs/concepts/configuration/secret.md#immutable-secrets#p4`) in `existing_knowledge_base/concepts/configuration/secret.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

