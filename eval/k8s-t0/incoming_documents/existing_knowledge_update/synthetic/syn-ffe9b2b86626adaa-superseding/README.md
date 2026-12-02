# Incoming document `syn-ffe9b2b86626adaa-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubeadm certificates are stored by default in /etc/kubernetes/pki.
- Value in the knowledge base: `/etc/kubernetes/pki`
- Value in this document: `/etc/kubernetes/certs`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate the necessary certificates", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#p3`)
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
   - `datasets/k8s-t0/docs/setup/best-practices/certificates.md`
     - section "where certificates are stored", block p1  (`content/en/docs/setup/best-practices/certificates.md#where-certificates-are-stored#p1`)
3. `datasets/k8s-t0/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

