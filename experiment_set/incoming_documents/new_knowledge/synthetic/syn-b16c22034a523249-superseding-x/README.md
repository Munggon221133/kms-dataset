# Incoming document `syn-b16c22034a523249-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: From Kubernetes v1.13.0, CoreDNS is the default DNS and kube-dns usage requires explicit handling in kubeadm config and upgrade.
- Value in the knowledge base: `v1.13.0`
- Value in this document: `v1.18.0`
- Takes effect: Kubernetes v1.18.0
- It is a new version of the existing page `existing_knowledge_base/reference/setup-tools/synthetic-b16c22034a523249-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-config.md`
     - section "intro", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-config.md#_intro#p4`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade.md`
     - section "kubeadm upgrade guidance", block p3  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md#kubeadm-upgrade-guidance#p3`)
3. `existing_knowledge_base/reference/setup-tools/synthetic-b16c22034a523249-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

