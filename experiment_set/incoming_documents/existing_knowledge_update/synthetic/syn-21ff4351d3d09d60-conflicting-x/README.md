# Incoming document `syn-21ff4351d3d09d60-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: For example, to build docs for Kubernetes 1.17, set K8S_RELEASE to 1.17.
- Value in the knowledge base: `1.17`
- Value in this document: `1.19`
- It is a new page. Suggested location: `existing_knowledge_base/contribute/generate-ref-docs/kubernetes-api.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/contribute/generate-ref-docs/kubectl.md`
     - section "setting build variables", block l2  (`content/en/docs/contribute/generate-ref-docs/kubectl.md#setting-build-variables#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

