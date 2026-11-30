# Incoming document `syn-c73c36d2852f9d92-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: CoreDNS is the default DNS server (GA) from Kubernetes version 1.11.
- Value in the knowledge base: `1.11`
- New information it adds: How to inspect resolv.conf, ndots behavior and dnsConfig tuning when debugging DNS resolution from Pods, including the k8s-app=kube-dns label on CoreDNS Pods.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/access-application-cluster/synthetic-c73c36d2852f9d92-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "intro", block p1  (`content/en/docs/tasks/access-application-cluster/configure-dns-cluster.md#_intro#p1`) in `existing_knowledge_base/tasks/access-application-cluster/configure-dns-cluster.md`
   - section "migrating to coredns > installing kube dns instead of coredns with kubeadm", block p1  (`content/en/docs/tasks/administer-cluster/coredns.md#migrating-to-coredns/installing-kube-dns-instead-of-coredns-with-kubeadm#p1`) in `existing_knowledge_base/tasks/administer-cluster/coredns.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

