# Incoming document `syn-8c3bf64092151707-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The kubeconfig file can be specified with the --kubeconfig flag.
- Value in the knowledge base: `--kubeconfig`
- Value in this document: `--kube-config-file`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/configuration/synthetic-8c3bf64092151707-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md`
     - section "intro", block p3  (`content/en/docs/concepts/configuration/organize-cluster-access-kubeconfig.md#_intro#p3`)
     - section "merging kubeconfig files", block l5  (`content/en/docs/concepts/configuration/organize-cluster-access-kubeconfig.md#merging-kubeconfig-files#l5`)
   - `existing_knowledge_base/reference/kubectl/overview.md`
     - section "intro", block p1  (`content/en/docs/reference/kubectl/overview.md#_intro#p1`)
3. `existing_knowledge_base/concepts/configuration/synthetic-8c3bf64092151707-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

