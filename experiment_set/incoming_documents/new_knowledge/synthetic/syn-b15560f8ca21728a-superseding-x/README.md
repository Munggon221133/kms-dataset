# Incoming document `syn-b15560f8ca21728a-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The base directory for the reference-docs repository is $GOPATH/src/github.com/kubernetes-sigs/reference-docs.
- Value in the knowledge base: `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
- Value in this document: `$GOPATH/src/k8s.io/reference-docs.`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/contribute/generate-ref-docs/synthetic-b15560f8ca21728a-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/contribute/generate-ref-docs/contribute-upstream.md`
     - section "cloning the kubernetes repository", block p4  (`content/en/docs/contribute/generate-ref-docs/contribute-upstream.md#cloning-the-kubernetes-repository#p4`)
   - `existing_knowledge_base/contribute/generate-ref-docs/kubectl.md`
     - section "setting up the local repositories", block l12  (`content/en/docs/contribute/generate-ref-docs/kubectl.md#setting-up-the-local-repositories#l12`)
   - `existing_knowledge_base/contribute/generate-ref-docs/kubernetes-api.md`
     - section "setting up the local repositories", block l9  (`content/en/docs/contribute/generate-ref-docs/kubernetes-api.md#setting-up-the-local-repositories#l9`)
3. `existing_knowledge_base/contribute/generate-ref-docs/synthetic-b15560f8ca21728a-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

