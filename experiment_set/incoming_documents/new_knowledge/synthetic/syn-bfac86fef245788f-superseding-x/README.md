# Incoming document `syn-bfac86fef245788f-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The node hostname can be overridden via the kubelet --hostname-override flag.
- Value in the knowledge base: `--hostname-override`
- Value in this document: `--node-hostname`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-bfac86fef245788f-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "node status > addresses", block l2  (`content/en/docs/concepts/architecture/nodes.md#node-status/addresses#l2`)
   - `existing_knowledge_base/reference/access-authn-authz/node.md`
     - section "overview", block p10  (`content/en/docs/reference/access-authn-authz/node.md#overview#p10`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md`
     - section "kubelet configuration patterns > providing instance specific configuration details", block l2  (`content/en/docs/setup/production-environment/tools/kubeadm/kubelet-integration.md#kubelet-configuration-patterns/providing-instance-specific-configuration-details#l2`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-bfac86fef245788f-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

