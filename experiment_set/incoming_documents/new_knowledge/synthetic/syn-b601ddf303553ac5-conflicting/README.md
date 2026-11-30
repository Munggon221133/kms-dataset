# Incoming document `syn-b601ddf303553ac5-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The /lgtm comment adds the lgtm label to a pull request.
- Value in the knowledge base: `/lgtm`
- Value in this document: `/reviewed`
- It is a new page. Suggested location: `existing_knowledge_base/contribute/participate/synthetic-b601ddf303553ac5-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/contribute/participate/_index.md`
     - section "how merging works", block l2  (`content/en/docs/contribute/participate/_index.md#how-merging-works#l2`)
   - `existing_knowledge_base/contribute/participate/roles-and-responsibilities.md`
     - section "members", block l3  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#members#l3`)
     - section "reviewers > using lgtm", block p2  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#reviewers/using-lgtm#p2`)
   - `existing_knowledge_base/contribute/review/for-approvers.md`
     - section "prow commands for reviewing", block t3  (`content/en/docs/contribute/review/for-approvers.md#prow-commands-for-reviewing#t3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

