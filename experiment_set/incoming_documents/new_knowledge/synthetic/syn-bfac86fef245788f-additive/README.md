# Incoming document `syn-bfac86fef245788f-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The node hostname can be overridden via the kubelet --hostname-override flag.
- Value in the knowledge base: `--hostname-override`
- New information it adds: Explains that the node name must match the kubelet client certificate CN and gives a systemd drop-in, re-registration steps and verification commands for using --hostname-override.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-bfac86fef245788f-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "node status > addresses", block l2  (`content/en/docs/concepts/architecture/nodes.md#node-status/addresses#l2`) in `existing_knowledge_base/concepts/architecture/nodes.md`
   - section "overview", block p10  (`content/en/docs/reference/access-authn-authz/node.md#overview#p10`) in `existing_knowledge_base/reference/access-authn-authz/node.md`
   - section "kubelet configuration patterns > providing instance specific configuration details", block l2  (`content/en/docs/setup/production-environment/tools/kubeadm/kubelet-integration.md#kubelet-configuration-patterns/providing-instance-specific-configuration-details#l2`) in `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

