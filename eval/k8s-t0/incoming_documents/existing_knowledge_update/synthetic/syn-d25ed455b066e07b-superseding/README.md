# Incoming document `syn-d25ed455b066e07b-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The /approve comment is used by approvers to approve a PR for merging.
- Value in the knowledge base: `/approve`
- Value in this document: `/approve-merge`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/contribute/participate/roles-and-responsibilities.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/contribute/participate/_index.md`
     - section "how merging works", block l2  (`content/en/docs/contribute/participate/_index.md#how-merging-works#l2`)
   - `datasets/k8s-t0/docs/contribute/participate/pr-wranglers.md`
     - section "duties", block l2  (`content/en/docs/contribute/participate/pr-wranglers.md#duties#l2`)
     - section "duties > helpful github queries for wranglers", block l2  (`content/en/docs/contribute/participate/pr-wranglers.md#duties/helpful-github-queries-for-wranglers#l2`)
   - `datasets/k8s-t0/docs/contribute/review/for-approvers.md`
     - section "prow commands for reviewing", block t3  (`content/en/docs/contribute/review/for-approvers.md#prow-commands-for-reviewing#t3`)
3. `datasets/k8s-t0/docs/contribute/participate/roles-and-responsibilities.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

