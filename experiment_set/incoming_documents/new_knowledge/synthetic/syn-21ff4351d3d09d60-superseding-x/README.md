# Incoming document `syn-21ff4351d3d09d60-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: For example, to build docs for Kubernetes 1.17, set K8S_RELEASE to 1.17.
- Value in the knowledge base: `1.17`
- Value in this document: `1.21`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/contribute/generate-ref-docs/synthetic-21ff4351d3d09d60-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/contribute/generate-ref-docs/kubectl.md`
     - section "setting build variables", block l2  (`content/en/docs/contribute/generate-ref-docs/kubectl.md#setting-build-variables#l2`)
   - `existing_knowledge_base/contribute/generate-ref-docs/kubernetes-api.md`
     - section "generating the api reference docs > setting build variables", block l1  (`content/en/docs/contribute/generate-ref-docs/kubernetes-api.md#generating-the-api-reference-docs/setting-build-variables#l1`)
3. `existing_knowledge_base/contribute/generate-ref-docs/synthetic-21ff4351d3d09d60-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

