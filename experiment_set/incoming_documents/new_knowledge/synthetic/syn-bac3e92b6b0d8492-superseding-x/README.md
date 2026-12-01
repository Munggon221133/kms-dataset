# Incoming document `syn-bac3e92b6b0d8492-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kube-dns usage with kubeadm is deprecated as of Kubernetes 1.18 and will be removed in a future release.
- Value in the knowledge base: `1.18`
- Value in this document: `1.21`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-bac3e92b6b0d8492-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > install addons > dns", block l1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/install-addons/dns#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/coredns.md`
     - section "migrating to coredns > installing kube dns instead of coredns with kubeadm", block p2  (`content/en/docs/tasks/administer-cluster/coredns.md#migrating-to-coredns/installing-kube-dns-instead-of-coredns-with-kubeadm#p2`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-bac3e92b6b0d8492-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

