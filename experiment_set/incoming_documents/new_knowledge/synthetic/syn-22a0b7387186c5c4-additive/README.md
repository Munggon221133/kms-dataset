# Incoming document `syn-22a0b7387186c5c4-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
- Value in the knowledge base: `v1.18`
- New information it adds: Documents the dns imageRepository/imageTag settings, re-running the addon phase alone, replica scaling and Corefile customization for kubeadm DNS addons.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-22a0b7387186c5c4-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init phase addon", block p6  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init-phase.md#kubeadm-init-phase-addon#p6`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init-phase.md`
   - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

