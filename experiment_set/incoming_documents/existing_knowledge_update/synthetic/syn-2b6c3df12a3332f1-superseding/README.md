# Incoming document `syn-2b6c3df12a3332f1-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: By default, kubectl looks for a file named `config` in the `$HOME/.kube` directory.
- Value in the knowledge base: `config in $HOME/.kube`
- Value in this document: `config in $HOME/.config/kube`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/kubectl/overview.md`
     - section "intro", block p1  (`content/en/docs/reference/kubectl/overview.md#_intro#p1`)
   - `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
     - section "explore the homekube directory", block p1  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#explore-the-homekube-directory#p1`)
3. `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

