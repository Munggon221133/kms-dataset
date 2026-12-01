# Incoming document `syn-b541fa4b8ea60abd-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The Kubernetes Slack channel for docs questions is #sig-docs.
- Value in the knowledge base: `#sig-docs`
- Value in this document: `#docs-help`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/contribute/new-content/synthetic-b541fa4b8ea60abd-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (6)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/contribute/_index.md`
     - section "get involved with sig docs", block l3  (`content/en/docs/contribute/_index.md#get-involved-with-sig-docs#l3`)
   - `existing_knowledge_base/contribute/advanced.md`
     - section "propose improvements", block p2  (`content/en/docs/contribute/advanced.md#propose-improvements#p2`)
   - `existing_knowledge_base/contribute/new-content/new-features.md`
     - section "for developers or other sig members > pr ready for review", block p2  (`content/en/docs/contribute/new-content/new-features.md#for-developers-or-other-sig-members/pr-ready-for-review#p2`)
     - section "for documentation contributors", block p2  (`content/en/docs/contribute/new-content/new-features.md#for-documentation-contributors#p2`)
   - `existing_knowledge_base/contribute/new-content/open-a-pr.md`
     - section "changes using github > addressing feedback in github", block p4  (`content/en/docs/contribute/new-content/open-a-pr.md#changes-using-github/addressing-feedback-in-github#p4`)
     - section "work from a local fork > addressing feedback locally > merge conflicts and rebasing", block p1  (`content/en/docs/contribute/new-content/open-a-pr.md#work-from-a-local-fork/addressing-feedback-locally/merge-conflicts-and-rebasing#p1`)
     - section "work from a local fork > create a branch", block l2  (`content/en/docs/contribute/new-content/open-a-pr.md#work-from-a-local-fork/create-a-branch#l2`)
     - section "work from a local fork > squashing commits", block p1  (`content/en/docs/contribute/new-content/open-a-pr.md#work-from-a-local-fork/squashing-commits#p1`)
   - `existing_knowledge_base/contribute/new-content/overview.md`
     - section "before you begin > choose which git branch to use", block p3  (`content/en/docs/contribute/new-content/overview.md#before-you-begin/choose-which-git-branch-to-use#p3`)
   - `existing_knowledge_base/contribute/review/for-approvers.md`
     - section "triage and categorize issues > triaging an issue", block p6  (`content/en/docs/contribute/review/for-approvers.md#triage-and-categorize-issues/triaging-an-issue#p6`)
3. `existing_knowledge_base/contribute/new-content/synthetic-b541fa4b8ea60abd-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

