# Incoming document `syn-40f9a50860e535f1-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The certificate decryption key is passed to kubeadm init and join with the --certificate-key flag.
- Value in the knowledge base: `--certificate-key`
- Value in this document: `--cert-decryption-key`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/setup-tools/synthetic-40f9a50860e535f1-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (4)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-certs.md`
     - section "kubeadm certs certificate key", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-certs.md#kubeadm-certs-certificate-key#p1`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "automating kubeadm", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm#l2`)
     - section "uploading control plane certificates to the cluster", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p1`)
     - section "uploading control plane certificates to the cluster", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p4`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
     - section "discovering what cluster ca to trust > token based discovery with ca pinning", block p9  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#discovering-what-cluster-ca-to-trust/token-based-discovery-with-ca-pinning#p9`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
     - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`)
3. `existing_knowledge_base/reference/setup-tools/synthetic-40f9a50860e535f1-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

