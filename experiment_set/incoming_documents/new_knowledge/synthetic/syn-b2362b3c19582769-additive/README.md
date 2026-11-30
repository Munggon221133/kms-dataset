# Incoming document `syn-b2362b3c19582769-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The --upload-certs flag on kubeadm init uploads control plane certificates for sharing.
- Value in the knowledge base: `--upload-certs`
- New information it adds: Explains the certificate key (kubeadm certs certificate-key and --certificate-key), the lifetime and deletion of the kubeadm-certs Secret, and manual versus automatic distribution.
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-b2362b3c19582769-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "uploading control plane certificates to the cluster", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`) in `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

