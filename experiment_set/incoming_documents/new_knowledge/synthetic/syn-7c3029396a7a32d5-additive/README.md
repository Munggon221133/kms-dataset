# Incoming document `syn-7c3029396a7a32d5-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Kubernetes follows the v0.4.0 release of the CNI specification.
- Value in the knowledge base: `v0.4.0`
- New information it adds: How a CNI configuration list is structured and chained, including the cniVersion field, capabilities, reverse-order teardown, file ordering, and how to test a configuration on one node.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/synthetic-7c3029396a7a32d5-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "intro", block l2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#_intro#l2`) in `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/network-plugins.md`
   - section "supported functionality and limitations > limitations > networking networking limitations > cni plugins", block l1  (`content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md#supported-functionality-and-limitations/limitations/networking-networking-limitations/cni-plugins#l1`) in `existing_knowledge_base/setup/production-environment/windows/intro-windows-in-kubernetes.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

