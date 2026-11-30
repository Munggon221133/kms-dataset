# Incoming document `syn-9c98278a38eb1d98-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubelet is passed the cluster DNS address using the --cluster-dns flag.
- Value in the knowledge base: `--cluster-dns`
- New information it adds: Explains that --cluster-dns accepts a comma-separated list of addresses written in order as nameserver entries, and how dnsPolicy and node-local caching affect which address Pods use.
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-9c98278a38eb1d98-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubelet configuration patterns > propagating cluster level configuration to each kubelet", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/kubelet-integration.md#kubelet-configuration-patterns/propagating-cluster-level-configuration-to-each-kubelet#p4`) in `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md`
   - section "does the service work by dns name", block p20  (`content/en/docs/tasks/debug-application-cluster/debug-service.md#does-the-service-work-by-dns-name#p20`) in `existing_knowledge_base/tasks/debug-application-cluster/debug-service.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

