# Incoming document `syn-b601ddf303553ac5-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The /lgtm comment adds the lgtm label to a pull request.
- Value in the knowledge base: `/lgtm`
- Value in this document: `/looks-good`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/contribute/participate/synthetic-b601ddf303553ac5-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/contribute/participate/_index.md`
     - section "how merging works", block l2  (`content/en/docs/contribute/participate/_index.md#how-merging-works#l2`)
   - `existing_knowledge_base/contribute/participate/roles-and-responsibilities.md`
     - section "members", block l3  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#members#l3`)
     - section "reviewers > using lgtm", block p2  (`content/en/docs/contribute/participate/roles-and-responsibilities.md#reviewers/using-lgtm#p2`)
   - `existing_knowledge_base/contribute/review/for-approvers.md`
     - section "prow commands for reviewing", block t3  (`content/en/docs/contribute/review/for-approvers.md#prow-commands-for-reviewing#t3`)
3. `existing_knowledge_base/contribute/participate/synthetic-b601ddf303553ac5-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

