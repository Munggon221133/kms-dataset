# Incoming document `syn-2ba4e675670cb67a-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The name segment of an annotation or label key must be 63 characters or less.
- Value in the knowledge base: `63 characters or less`
- New information it adds: Gives guidance on designing key naming schemes plus client-side and server-side dry-run validation of keys, and contrasts key rules with value rules.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/synthetic-2ba4e675670cb67a-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "syntax and character set", block p1  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set#p1`) in `existing_knowledge_base/concepts/overview/working-with-objects/annotations.md`
   - section "syntax and character set", block p1  (`content/en/docs/concepts/overview/working-with-objects/labels.md#syntax-and-character-set#p1`) in `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

