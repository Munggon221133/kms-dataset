# Incoming document `syn-72ed4f1345f90a78-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubeadm requires at least 2 CPUs on the machine.
- Value in the knowledge base: `2 CPUs`
- Value in this document: `1 CPU`
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-72ed4f1345f90a78-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "before you begin", block l2  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#before-you-begin#l2`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "before you begin", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#before-you-begin#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

