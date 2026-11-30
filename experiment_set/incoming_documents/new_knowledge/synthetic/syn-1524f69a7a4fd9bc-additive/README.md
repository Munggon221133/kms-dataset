# Incoming document `syn-1524f69a7a4fd9bc-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubeadm upgrade node phases support was introduced in v1.15.0.
- Value in the knowledge base: `v1.15.0`
- New information it adds: A step-by-step worked example of running kubeadm upgrade node phases individually on worker and secondary control-plane nodes, with verification and troubleshooting.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-1524f69a7a4fd9bc-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "intro", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md#_intro#p1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md`
   - section "kubeadm upgrade guidance", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md#kubeadm-upgrade-guidance#p4`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

