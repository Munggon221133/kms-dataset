# Incoming document `syn-af8dc3c5b53a92ef-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The DNS Service is named kube-dns for both CoreDNS and kube-dns deployments.
- Value in the knowledge base: `kube-dns`
- Value in this document: `coredns`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-af8dc3c5b53a92ef-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > install addons > dns", block l1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/install-addons/dns#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/dns-custom-nameservers.md`
     - section "introduction", block p3  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#introduction#p3`)
   - `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
     - section "before you begin > is dns service up", block p4  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#before-you-begin/is-dns-service-up#p4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

