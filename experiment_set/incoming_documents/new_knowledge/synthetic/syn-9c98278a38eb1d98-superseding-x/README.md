# Incoming document `syn-9c98278a38eb1d98-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The kubelet is passed the cluster DNS address using the --cluster-dns flag.
- Value in the knowledge base: `--cluster-dns`
- Value in this document: `--cluster-nameserver`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/production-environment/synthetic-9c98278a38eb1d98-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md`
     - section "kubelet configuration patterns > propagating cluster level configuration to each kubelet", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/kubelet-integration.md#kubelet-configuration-patterns/propagating-cluster-level-configuration-to-each-kubelet#p4`)
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-service.md`
     - section "does the service work by dns name", block p20  (`content/en/docs/tasks/debug-application-cluster/debug-service.md#does-the-service-work-by-dns-name#p20`)
3. `existing_knowledge_base/setup/production-environment/synthetic-9c98278a38eb1d98-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

