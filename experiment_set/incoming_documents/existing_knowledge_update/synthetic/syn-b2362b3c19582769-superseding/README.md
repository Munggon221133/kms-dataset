# Incoming document `syn-b2362b3c19582769-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The --upload-certs flag on kubeadm init uploads control plane certificates for sharing.
- Value in the knowledge base: `--upload-certs`
- Value in this document: `--upload-control-plane-certs`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "uploading control plane certificates to the cluster", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p1`)
3. `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

