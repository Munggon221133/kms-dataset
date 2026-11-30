# Incoming document `syn-001a037bcc5d6f50-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubeadm writes static Pod manifests to /etc/kubernetes/manifests.
- Value in the knowledge base: `/etc/kubernetes/manifests`
- Value in this document: `/etc/kubernetes/static-pods`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "constants and well known values and paths", block l3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#constants-and-well-known-values-and-paths#l3`)
     - section "kubeadm init workflow internal design > generate static pod manifests for control plane components", block p1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-static-pod-manifests-for-control-plane-components#p1`)
3. `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

