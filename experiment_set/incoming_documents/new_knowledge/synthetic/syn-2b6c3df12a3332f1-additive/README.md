# Incoming document `syn-2b6c3df12a3332f1-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: By default, kubectl looks for a file named `config` in the `$HOME/.kube` directory.
- Value in the knowledge base: `config in $HOME/.kube`
- New information it adds: Explains protecting kubeconfig files (chmod 600, short-lived exec credentials, not committing them) and inspecting the effective configuration with kubectl config view --minify.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-2b6c3df12a3332f1-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "intro", block p3  (`content/en/docs/concepts/configuration/organize-cluster-access-kubeconfig.md#_intro#p3`) in `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md`
   - section "intro", block p1  (`content/en/docs/reference/kubectl/overview.md#_intro#p1`) in `existing_knowledge_base/reference/kubectl/overview.md`
   - section "explore the homekube directory", block p1  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#explore-the-homekube-directory#p1`) in `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

