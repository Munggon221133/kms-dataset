# Incoming document `syn-f879e8bd36ee1380-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The Linux bridge created by kubenet is named `cbr0`.
- Value in the knowledge base: `cbr0`
- Value in this document: `kbr0`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/extend-kubernetes/synthetic-f879e8bd36ee1380-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/cluster-administration/networking.md`
     - section "how to implement the kubernetes networking model > google compute engine gce", block p1  (`content/en/docs/concepts/cluster-administration/networking.md#how-to-implement-the-kubernetes-networking-model/google-compute-engine-gce#p1`)
   - `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/network-plugins.md`
     - section "intro", block l2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#_intro#l2`)
     - section "network plugin requirements > kubenet", block p2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#network-plugin-requirements/kubenet#p2`)
3. `existing_knowledge_base/concepts/extend-kubernetes/synthetic-f879e8bd36ee1380-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

