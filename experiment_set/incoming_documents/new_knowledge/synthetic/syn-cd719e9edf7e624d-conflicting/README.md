# Incoming document `syn-cd719e9edf7e624d-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubernetes.io/ and k8s.io/ prefixes are reserved for Kubernetes core components.
- Value in the knowledge base: ``kubernetes.io/` and `k8s.io/``
- Value in this document: ``kubernetes.org/` and `k8s.org/``
- It is a new page. Suggested location: `existing_knowledge_base/concepts/overview/synthetic-cd719e9edf7e624d-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/overview/working-with-objects/annotations.md`
     - section "syntax and character set", block p3  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set#p3`)
   - `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
     - section "syntax and character set", block p3  (`content/en/docs/concepts/overview/working-with-objects/labels.md#syntax-and-character-set#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

