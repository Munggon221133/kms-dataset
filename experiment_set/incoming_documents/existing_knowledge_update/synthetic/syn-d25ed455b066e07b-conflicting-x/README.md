# Incoming document `syn-d25ed455b066e07b-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The /approve comment is used by approvers to approve a PR for merging.
- Value in the knowledge base: `/approve`
- Value in this document: `/merge`
- It is a new page. Suggested location: `existing_knowledge_base/contribute/participate/roles-and-responsibilities.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/contribute/participate/_index.md`
     - section "how merging works", block l2  (`content/en/docs/contribute/participate/_index.md#how-merging-works#l2`)
   - `existing_knowledge_base/contribute/participate/pr-wranglers.md`
     - section "duties", block l2  (`content/en/docs/contribute/participate/pr-wranglers.md#duties#l2`)
     - section "duties > helpful github queries for wranglers", block l2  (`content/en/docs/contribute/participate/pr-wranglers.md#duties/helpful-github-queries-for-wranglers#l2`)
   - `existing_knowledge_base/contribute/review/for-approvers.md`
     - section "prow commands for reviewing", block t3  (`content/en/docs/contribute/review/for-approvers.md#prow-commands-for-reviewing#t3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

