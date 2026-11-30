# Incoming document `syn-ab365d70632a80e0-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The default cluster domain is `cluster.local`.
- Value in the knowledge base: `cluster.local`
- New information it adds: Explains that the cluster domain is set by both the kubelet clusterDomain setting and the CoreDNS zone, how the Pod resolv.conf search path and ndots:5 option work, and how to tune ndots with dnsConfig.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/synthetic-ab365d70632a80e0-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "cfssl", block l2  (`content/en/docs/concepts/cluster-administration/certificates.md#cfssl#l2`) in `existing_knowledge_base/concepts/cluster-administration/certificates.md`
   - section "easyrsa", block l2  (`content/en/docs/concepts/cluster-administration/certificates.md#easyrsa#l2`) in `existing_knowledge_base/concepts/cluster-administration/certificates.md`
   - section "openssl", block l2  (`content/en/docs/concepts/cluster-administration/certificates.md#openssl#l2`) in `existing_knowledge_base/concepts/cluster-administration/certificates.md`
   - section "pods > aaaaa records", block p3  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/aaaaa-records#p3`) in `existing_knowledge_base/concepts/services-networking/dns-pod-service.md`
   - section "pod identity > stable network id", block p8  (`content/en/docs/concepts/workloads/controllers/statefulset.md#pod-identity/stable-network-id#p8`) in `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
   - section "kubeadm init workflow internal design > generate the necessary certificates", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

