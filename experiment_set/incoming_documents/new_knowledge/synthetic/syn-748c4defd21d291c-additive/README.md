# Incoming document `syn-748c4defd21d291c-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: If imagePullPolicy is omitted and the image tag is :latest or omitted, Always is applied.
- Value in the knowledge base: `Always`
- New information it adds: The defaulted pull policy is stored on the Pod object at creation and is immutable on running Pods, so it must be changed via the owning controller's template; plus digest, credential and event-observation notes.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/containers/synthetic-748c4defd21d291c-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "container images", block l2  (`content/en/docs/concepts/configuration/overview.md#container-images#l2`) in `existing_knowledge_base/concepts/configuration/overview.md`
   - section "updating images", block l2  (`content/en/docs/concepts/containers/images.md#updating-images#l2`) in `existing_knowledge_base/concepts/containers/images.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

