# Incoming document `syn-0048d4ce31621d82-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The `cluster-info` ConfigMap lives in the `kube-public` namespace.
- Value in the knowledge base: `kube-public`
- Value in this document: `kube-discovery`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/reference/setup-tools/synthetic-0048d4ce31621d82-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/reference/access-authn-authz/bootstrap-tokens.md`
     - section "configmap signing", block p4  (`content/en/docs/reference/access-authn-authz/bootstrap-tokens.md#configmap-signing#p4`)
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > configure tls bootstrapping for node joining > create the public cluster info configmap", block p1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/configure-tls-bootstrapping-for-node-joining/create-the-public-cluster-info-configmap#p1`)
     - section "kubeadm join phases internal design > discovery cluster info > shared token discovery", block p1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-join-phases-internal-design/discovery-cluster-info/shared-token-discovery#p1`)
   - `datasets/k8s-t0/docs/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

