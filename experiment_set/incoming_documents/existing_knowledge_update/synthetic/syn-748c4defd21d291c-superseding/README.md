# Incoming document `syn-748c4defd21d291c-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: If imagePullPolicy is omitted and the image tag is :latest or omitted, Always is applied.
- Value in the knowledge base: `Always`
- Value in this document: `IfNotPresent`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/containers/images.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/configuration/overview.md`
     - section "container images", block l2  (`content/en/docs/concepts/configuration/overview.md#container-images#l2`)
3. `existing_knowledge_base/concepts/containers/images.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

