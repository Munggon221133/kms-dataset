# Incoming document `syn-af8dc3c5b53a92ef-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The DNS Service is named kube-dns for both CoreDNS and kube-dns deployments.
- Value in the knowledge base: `kube-dns`
- Value in this document: `coredns`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/tasks/administer-cluster/synthetic-af8dc3c5b53a92ef-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > install addons > dns", block l1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/install-addons/dns#l1`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/dns-custom-nameservers.md`
     - section "introduction", block p3  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#introduction#p3`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/dns-debugging-resolution.md`
     - section "before you begin > is dns service up", block p4  (`content/en/docs/tasks/administer-cluster/dns-debugging-resolution.md#before-you-begin/is-dns-service-up#p4`)
3. `datasets/k8s-t0/docs/tasks/administer-cluster/synthetic-af8dc3c5b53a92ef-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

