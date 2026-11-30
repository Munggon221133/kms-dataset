# Incoming document `syn-bac3e92b6b0d8492-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kube-dns usage with kubeadm is deprecated as of Kubernetes 1.18 and will be removed in a future release.
- Value in the knowledge base: `1.18`
- New information it adds: Shows how to identify which DNS add-on runs by container image, read the CoreDNS Corefile plugins, add a stub domain, and scale the DNS Deployment.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-bac3e92b6b0d8492-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > install addons > dns", block l1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/install-addons/dns#l1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "migrating to coredns > installing kube dns instead of coredns with kubeadm", block p2  (`content/en/docs/tasks/administer-cluster/coredns.md#migrating-to-coredns/installing-kube-dns-instead-of-coredns-with-kubeadm#p2`) in `existing_knowledge_base/tasks/administer-cluster/coredns.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

