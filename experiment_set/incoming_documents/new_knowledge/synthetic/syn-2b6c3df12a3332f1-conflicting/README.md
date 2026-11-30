# Incoming document `syn-2b6c3df12a3332f1-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: By default, kubectl looks for a file named `config` in the `$HOME/.kube` directory.
- Value in the knowledge base: `config in $HOME/.kube`
- Value in this document: `config in $HOME/.config/kube`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-2b6c3df12a3332f1-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md`
     - section "intro", block p3  (`content/en/docs/concepts/configuration/organize-cluster-access-kubeconfig.md#_intro#p3`)
   - `existing_knowledge_base/reference/kubectl/overview.md`
     - section "intro", block p1  (`content/en/docs/reference/kubectl/overview.md#_intro#p1`)
   - `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
     - section "explore the homekube directory", block p1  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#explore-the-homekube-directory#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

