# Incoming document `syn-b15560f8ca21728a-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The base directory for the reference-docs repository is $GOPATH/src/github.com/kubernetes-sigs/reference-docs.
- Value in the knowledge base: `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
- Value in this document: `$HOME/src/reference-docs`
- It is a new page. Suggested location: `existing_knowledge_base/contribute/generate-ref-docs/synthetic-b15560f8ca21728a-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/contribute/generate-ref-docs/contribute-upstream.md`
     - section "cloning the kubernetes repository", block p4  (`content/en/docs/contribute/generate-ref-docs/contribute-upstream.md#cloning-the-kubernetes-repository#p4`)
   - `existing_knowledge_base/contribute/generate-ref-docs/kubectl.md`
     - section "setting up the local repositories", block l12  (`content/en/docs/contribute/generate-ref-docs/kubectl.md#setting-up-the-local-repositories#l12`)
   - `existing_knowledge_base/contribute/generate-ref-docs/kubernetes-api.md`
     - section "setting up the local repositories", block l9  (`content/en/docs/contribute/generate-ref-docs/kubernetes-api.md#setting-up-the-local-repositories#l9`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

