# Incoming document `syn-ab365d70632a80e0-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The default cluster domain is `cluster.local`.
- Value in the knowledge base: `cluster.local`
- Value in this document: `k8s.local`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/cluster-administration/certificates.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/dns-pod-service.md`
     - section "pods > aaaaa records", block p3  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/aaaaa-records#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "pod identity > stable network id", block p8  (`content/en/docs/concepts/workloads/controllers/statefulset.md#pod-identity/stable-network-id#p8`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate the necessary certificates", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#l2`)
3. `existing_knowledge_base/concepts/cluster-administration/certificates.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

