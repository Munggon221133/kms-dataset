# Incoming document `syn-b601ddf303553ac5-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The /lgtm comment adds the lgtm label to a pull request.
- Value in the knowledge base: `/lgtm`
- New information it adds: Describes withdrawing a review with '/lgtm cancel', the label being cleared when more commits are pushed, and how to read the lgtm/approved/hold labels when triaging.
- It is a new page. Suggested location: `existing_knowledge_base/contribute/participate/synthetic-b601ddf303553ac5-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "how merging works", block l2  (`content/en/docs/contribute/participate/_index.md#how-merging-works#l2`) in `existing_knowledge_base/contribute/participate/_index.md`
   - section "members", block l3  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#members#l3`) in `existing_knowledge_base/contribute/participate/roles-and-responsibilities.md`
   - section "reviewers > using lgtm", block p2  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#reviewers/using-lgtm#p2`) in `existing_knowledge_base/contribute/participate/roles-and-responsibilities.md`
   - section "prow commands for reviewing", block t3  (`content/en/docs/contribute/review/for-approvers.md#prow-commands-for-reviewing#t3`) in `existing_knowledge_base/contribute/review/for-approvers.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

