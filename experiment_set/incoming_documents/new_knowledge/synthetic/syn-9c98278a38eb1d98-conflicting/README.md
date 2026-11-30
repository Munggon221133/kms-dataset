# Incoming document `syn-9c98278a38eb1d98-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubelet is passed the cluster DNS address using the --cluster-dns flag.
- Value in the knowledge base: `--cluster-dns`
- Value in this document: `--cluster-nameserver`
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-9c98278a38eb1d98-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md`
     - section "kubelet configuration patterns > propagating cluster level configuration to each kubelet", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/kubelet-integration.md#kubelet-configuration-patterns/propagating-cluster-level-configuration-to-each-kubelet#p4`)
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-service.md`
     - section "does the service work by dns name", block p20  (`content/en/docs/tasks/debug-application-cluster/debug-service.md#does-the-service-work-by-dns-name#p20`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

