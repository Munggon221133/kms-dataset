# Incoming document `syn-21ff4351d3d09d60-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: For example, to build docs for Kubernetes 1.17, set K8S_RELEASE to 1.17.
- Value in the knowledge base: `1.17`
- New information it adds: Preparation and troubleshooting guidance for the reference docs build: checking that the release branch exists, scripting the environment variables, verifying clean trees and reviewing generated output.
- It is a new page. Suggested location: `existing_knowledge_base/contribute/generate-ref-docs/synthetic-21ff4351d3d09d60-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "setting build variables", block l2  (`content/en/docs/contribute/generate-ref-docs/kubectl.md#setting-build-variables#l2`) in `existing_knowledge_base/contribute/generate-ref-docs/kubectl.md`
   - section "generating the api reference docs > setting build variables", block l1  (`content/en/docs/contribute/generate-ref-docs/kubernetes-api.md#generating-the-api-reference-docs/setting-build-variables#l1`) in `existing_knowledge_base/contribute/generate-ref-docs/kubernetes-api.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

