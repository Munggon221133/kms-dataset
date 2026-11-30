# Incoming document `syn-8c3bf64092151707-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubeconfig file can be specified with the --kubeconfig flag.
- Value in the knowledge base: `--kubeconfig`
- New information it adds: Describes the kubectl config subcommands for viewing, switching and minifying kubeconfig data, how to flatten a merged configuration to a single file, and file permission guidance.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/configuration/synthetic-8c3bf64092151707-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "intro", block p3  (`content/en/docs/concepts/configuration/organize-cluster-access-kubeconfig.md#_intro#p3`) in `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md`
   - section "merging kubeconfig files", block l5  (`content/en/docs/concepts/configuration/organize-cluster-access-kubeconfig.md#merging-kubeconfig-files#l5`) in `existing_knowledge_base/concepts/configuration/organize-cluster-access-kubeconfig.md`
   - section "intro", block p1  (`content/en/docs/reference/kubectl/overview.md#_intro#p1`) in `existing_knowledge_base/reference/kubectl/overview.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

