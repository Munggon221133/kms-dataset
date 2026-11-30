# Incoming document `syn-cd719e9edf7e624d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubernetes.io/ and k8s.io/ prefixes are reserved for Kubernetes core components.
- Value in the knowledge base: ``kubernetes.io/` and `k8s.io/``
- New information it adds: Guidance on choosing between labels and annotations, designing own-prefix keys, and auditing keys with kubectl, while restating the reserved prefixes unchanged.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/synthetic-cd719e9edf7e624d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "syntax and character set", block p3  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set#p3`) in `existing_knowledge_base/concepts/overview/working-with-objects/annotations.md`
   - section "syntax and character set", block p3  (`content/en/docs/concepts/overview/working-with-objects/labels.md#syntax-and-character-set#p3`) in `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

