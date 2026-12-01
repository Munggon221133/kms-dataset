# Incoming document `syn-91b605a5c653d3cd-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: By default, kubeadm pulls images from k8s.gcr.io.
- Value in the knowledge base: `k8s.gcr.io`
- Value in this document: `registry.k8s.io`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/setup-tools/synthetic-91b605a5c653d3cd-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > generate static pod manifest for local etcd", block l4  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-static-pod-manifest-for-local-etcd#l4`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using custom images", block l3  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images#l3`)
     - section "using custom images", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images#p1`)
3. `existing_knowledge_base/reference/setup-tools/synthetic-91b605a5c653d3cd-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

