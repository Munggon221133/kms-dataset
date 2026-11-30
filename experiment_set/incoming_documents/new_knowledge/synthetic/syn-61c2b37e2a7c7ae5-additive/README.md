# Incoming document `syn-61c2b37e2a7c7ae5-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubeadm configuration file is passed using the --config flag.
- Value in the knowledge base: `--config`
- New information it adds: How to structure, generate (config print), migrate, dry-run and share kubeadm configuration files across init and join, including a control-plane JoinConfiguration example.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-61c2b37e2a7c7ae5-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "using kubeadm init with a configuration file", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-kubeadm-init-with-a-configuration-file#p2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "using kubeadm join with a configuration file", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-kubeadm-join-with-a-configuration-file#p2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

