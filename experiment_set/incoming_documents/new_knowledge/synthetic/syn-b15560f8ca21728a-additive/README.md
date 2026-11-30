# Incoming document `syn-b15560f8ca21728a-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The base directory for the reference-docs repository is $GOPATH/src/github.com/kubernetes-sigs/reference-docs.
- Value in the knowledge base: `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
- New information it adds: Describes workspace preparation for reference doc generation: required tools, environment variables, repository separation, release selection and cleanup of generated files.
- It is a new page. Suggested location: `existing_knowledge_base/contribute/generate-ref-docs/synthetic-b15560f8ca21728a-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "cloning the kubernetes repository", block p4  (`content/en/docs/contribute/generate-ref-docs/contribute-upstream.md#cloning-the-kubernetes-repository#p4`) in `existing_knowledge_base/contribute/generate-ref-docs/contribute-upstream.md`
   - section "setting up the local repositories", block l12  (`content/en/docs/contribute/generate-ref-docs/kubectl.md#setting-up-the-local-repositories#l12`) in `existing_knowledge_base/contribute/generate-ref-docs/kubectl.md`
   - section "setting up the local repositories", block l9  (`content/en/docs/contribute/generate-ref-docs/kubernetes-api.md#setting-up-the-local-repositories#l9`) in `existing_knowledge_base/contribute/generate-ref-docs/kubernetes-api.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

