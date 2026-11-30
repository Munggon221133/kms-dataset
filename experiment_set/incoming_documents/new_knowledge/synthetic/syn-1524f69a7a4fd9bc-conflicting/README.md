# Incoming document `syn-1524f69a7a4fd9bc-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubeadm upgrade node phases support was introduced in v1.15.0.
- Value in the knowledge base: `v1.15.0`
- Value in this document: `v1.17.0`
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-1524f69a7a4fd9bc-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md`
     - section "intro", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md#_intro#p1`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade.md`
     - section "kubeadm upgrade guidance", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md#kubeadm-upgrade-guidance#p4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

