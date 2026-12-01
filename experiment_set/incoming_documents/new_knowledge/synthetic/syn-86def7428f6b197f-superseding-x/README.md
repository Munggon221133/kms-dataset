# Incoming document `syn-86def7428f6b197f-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubeadm bootstrap tokens expire after 24 hours by default.
- Value in the knowledge base: `24 hours`
- Value in this document: `8 hours`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/production-environment/synthetic-86def7428f6b197f-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > configure tls bootstrapping for node joining > create a bootstrap token", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/configure-tls-bootstrapping-for-node-joining/create-a-bootstrap-token#l2`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "instructions > joining your nodes", block p8  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/joining-your-nodes#p8`)
3. `existing_knowledge_base/setup/production-environment/synthetic-86def7428f6b197f-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

