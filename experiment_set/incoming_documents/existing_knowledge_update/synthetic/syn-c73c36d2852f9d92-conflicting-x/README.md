# Incoming document `syn-c73c36d2852f9d92-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: CoreDNS is the default DNS server (GA) from Kubernetes version 1.11.
- Value in the knowledge base: `1.11`
- Value in this document: `1.14`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/access-application-cluster/configure-dns-cluster.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
   - `existing_knowledge_base/tasks/administer-cluster/coredns.md`
     - section "migrating to coredns > installing kube dns instead of coredns with kubeadm", block p1  (`content/en/docs/tasks/administer-cluster/coredns.md#migrating-to-coredns/installing-kube-dns-instead-of-coredns-with-kubeadm#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

