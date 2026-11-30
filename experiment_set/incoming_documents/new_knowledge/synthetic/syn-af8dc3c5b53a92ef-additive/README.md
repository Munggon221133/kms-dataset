# Incoming document `syn-af8dc3c5b53a92ef-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The DNS Service is named kube-dns for both CoreDNS and kube-dns deployments.
- Value in the knowledge base: `kube-dns`
- New information it adds: Gives a health-check procedure for cluster DNS: locating Pods by the k8s-app=kube-dns label, verifying Service endpoints, matching the Service cluster IP to the kubelet clusterDNS setting, and reading logs and metrics.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-af8dc3c5b53a92ef-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > install addons > dns", block l1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/install-addons/dns#l1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "introduction", block p3  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#introduction#p3`) in `existing_knowledge_base/tasks/administer-cluster/dns-custom-nameservers.md`
   - section "before you begin > is dns service up", block p4  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#before-you-begin/is-dns-service-up#p4`) in `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

