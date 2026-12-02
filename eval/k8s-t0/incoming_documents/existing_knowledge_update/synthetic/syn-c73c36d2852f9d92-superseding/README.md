# Incoming document `syn-c73c36d2852f9d92-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: CoreDNS is the default DNS server (GA) from Kubernetes version 1.11.
- Value in the knowledge base: `1.11`
- Value in this document: `1.13`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/tasks/access-application-cluster/configure-dns-cluster.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/coredns.md`
     - section "migrating to coredns > installing kube dns instead of coredns with kubeadm", block p1  (`content/en/docs/tasks/administer-cluster/coredns.md#migrating-to-coredns/installing-kube-dns-instead-of-coredns-with-kubeadm#p1`)
3. `datasets/k8s-t0/docs/tasks/access-application-cluster/configure-dns-cluster.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

