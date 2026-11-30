# Incoming document `syn-f879e8bd36ee1380-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The Linux bridge created by kubenet is named `cbr0`.
- Value in the knowledge base: `cbr0`
- New information it adds: Gives troubleshooting steps for kubenet: inspecting bridge and veth pairs, checking pod CIDR and routes, MTU override flag, and the bridge-nf-call-iptables sysctl.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/synthetic-f879e8bd36ee1380-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "how to implement the kubernetes networking model > google compute engine gce", block p1  (`content/en/docs/concepts/cluster-administration/networking.md#how-to-implement-the-kubernetes-networking-model/google-compute-engine-gce#p1`) in `existing_knowledge_base/concepts/cluster-administration/networking.md`
   - section "intro", block l2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#_intro#l2`) in `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/network-plugins.md`
   - section "network plugin requirements > kubenet", block p2  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md#network-plugin-requirements/kubenet#p2`) in `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/network-plugins.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

