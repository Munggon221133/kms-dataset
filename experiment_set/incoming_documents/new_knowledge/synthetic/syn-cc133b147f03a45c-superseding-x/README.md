# Incoming document `syn-cc133b147f03a45c-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Ubuntu 16.04 is a supported operating system for Kubernetes installation tools.
- Value in the knowledge base: `16.04`
- Value in this document: `18.04, 20.04 (16.04 dropped)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/production-environment/synthetic-cc133b147f03a45c-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/setup/production-environment/tools/kops.md`
     - section "intro", block l3  (`content/en/docs/setup/production-environment/tools/kops.md#_intro#l3`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "before you begin", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#before-you-begin#l1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubespray.md`
     - section "intro", block l3  (`content/en/docs/setup/production-environment/tools/kubespray.md#_intro#l3`)
3. `existing_knowledge_base/setup/production-environment/synthetic-cc133b147f03a45c-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

