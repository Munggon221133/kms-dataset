# Incoming document `syn-b16c22034a523249-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: From Kubernetes v1.13.0, CoreDNS is the default DNS and kube-dns usage requires explicit handling in kubeadm config and upgrade.
- Value in the knowledge base: `v1.13.0`
- New information it adds: Explains tuning the kubeadm DNS add-on: dns.type and image fields in ClusterConfiguration, DNS service address, Corefile customization, upstream resolvers and scaling.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-b16c22034a523249-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "intro", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-config.md#_intro#p4`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-config.md`
   - section "kubeadm upgrade guidance", block p3  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md#kubeadm-upgrade-guidance#p3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

