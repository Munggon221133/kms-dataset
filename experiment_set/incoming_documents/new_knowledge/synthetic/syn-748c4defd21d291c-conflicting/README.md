# Incoming document `syn-748c4defd21d291c-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: If imagePullPolicy is omitted and the image tag is :latest or omitted, Always is applied.
- Value in the knowledge base: `Always`
- Value in this document: `Never`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/containers/synthetic-748c4defd21d291c-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/overview.md`
     - section "container images", block l2  (`content/en/docs/concepts/configuration/overview.md#container-images#l2`)
   - `existing_knowledge_base/concepts/containers/images.md`
     - section "updating images", block l2  (`content/en/docs/concepts/containers/images.md#updating-images#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

