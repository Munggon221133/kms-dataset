# Incoming document `syn-91b605a5c653d3cd-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: By default, kubeadm pulls images from k8s.gcr.io.
- Value in the knowledge base: `k8s.gcr.io`
- New information it adds: Explains how to stage kubeadm images for offline installs: listing with kubeadm config images list, pre-pulling, saving to archives, mirroring to a private registry via imageRepository, and preflight verification.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-91b605a5c653d3cd-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > generate static pod manifest for local etcd", block l4  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-static-pod-manifest-for-local-etcd#l4`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "using custom images", block l3  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images#l3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "using custom images", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-custom-images#p1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

