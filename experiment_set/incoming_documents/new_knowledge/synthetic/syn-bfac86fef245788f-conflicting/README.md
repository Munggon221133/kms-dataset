# Incoming document `syn-bfac86fef245788f-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The node hostname can be overridden via the kubelet --hostname-override flag.
- Value in the knowledge base: `--hostname-override`
- Value in this document: `--node-name`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-bfac86fef245788f-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/architecture/nodes.md`
     - section "node status > addresses", block l2  (`content/en/docs/concepts/architecture/nodes.md#node-status/addresses#l2`)
   - `existing_knowledge_base/reference/access-authn-authz/node.md`
     - section "overview", block p10  (`content/en/docs/reference/access-authn-authz/node.md#overview#p10`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md`
     - section "kubelet configuration patterns > providing instance specific configuration details", block l2  (`content/en/docs/setup/production-environment/tools/kubeadm/kubelet-integration.md#kubelet-configuration-patterns/providing-instance-specific-configuration-details#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

