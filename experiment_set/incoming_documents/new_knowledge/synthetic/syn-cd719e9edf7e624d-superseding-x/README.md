# Incoming document `syn-cd719e9edf7e624d-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The kubernetes.io/ and k8s.io/ prefixes are reserved for Kubernetes core components.
- Value in the knowledge base: ``kubernetes.io/` and `k8s.io/``
- Value in this document: ``kubernetes.dev/` and `k8s.dev/``
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/overview/synthetic-cd719e9edf7e624d-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/overview/working-with-objects/annotations.md`
     - section "syntax and character set", block p3  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set#p3`)
   - `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
     - section "syntax and character set", block p3  (`content/en/docs/concepts/overview/working-with-objects/labels.md#syntax-and-character-set#p3`)
3. `existing_knowledge_base/concepts/overview/synthetic-cd719e9edf7e624d-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

