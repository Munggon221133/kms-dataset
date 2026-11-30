# Incoming document `syn-84b2849098227555-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubectl reads files with suffixes .yaml, .yml, or .json.
- Value in the knowledge base: `.yaml, .yml, or .json`
- New information it adds: Describes repository layout patterns for manifest directories: one directory per app, recursive apply with -R, file ordering by name, and keeping non-manifest files out of the directory.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-84b2849098227555-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "organizing resource configurations", block p11  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#organizing-resource-configurations#p11`) in `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md`
   - section "using kubectl", block l1  (`content/en/docs/concepts/configuration/overview.md#using-kubectl#l1`) in `existing_knowledge_base/concepts/configuration/overview.md`
   - section "creating objects", block p1  (`content/en/docs/reference/kubectl/cheatsheet.md#creating-objects#p1`) in `existing_knowledge_base/reference/kubectl/cheatsheet.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

