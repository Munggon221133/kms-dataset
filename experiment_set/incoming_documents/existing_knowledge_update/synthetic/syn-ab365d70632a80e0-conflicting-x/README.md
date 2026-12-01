# Incoming document `syn-ab365d70632a80e0-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The default cluster domain is `cluster.local`.
- Value in the knowledge base: `cluster.local`
- Value in this document: `cluster.internal`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/certificates.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/services-networking/dns-pod-service.md`
     - section "pods > aaaaa records", block p3  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/aaaaa-records#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "pod identity > stable network id", block p8  (`content/en/docs/concepts/workloads/controllers/statefulset.md#pod-identity/stable-network-id#p8`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate the necessary certificates", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

