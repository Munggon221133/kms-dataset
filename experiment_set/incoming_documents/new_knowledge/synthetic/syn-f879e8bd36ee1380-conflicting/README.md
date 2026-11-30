# Incoming document `syn-f879e8bd36ee1380-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The Linux bridge created by kubenet is named `cbr0`.
- Value in the knowledge base: `cbr0`
- Value in this document: `kbr0`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/synthetic-f879e8bd36ee1380-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/cluster-administration/networking.md`
     - section "how to implement the kubernetes networking model > google compute engine gce", block p1  (`content/en/docs/concepts/cluster-administration/networking.md#how-to-implement-the-kubernetes-networking-model/google-compute-engine-gce#p1`)
   - `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/network-plugins.md`
     - section "intro", block l2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#_intro#l2`)
     - section "network plugin requirements > kubenet", block p2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#network-plugin-requirements/kubenet#p2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

