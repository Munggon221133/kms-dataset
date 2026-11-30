# Incoming document `syn-40f9a50860e535f1-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The certificate decryption key is passed to kubeadm init and join with the --certificate-key flag.
- Value in the knowledge base: `--certificate-key`
- New information it adds: Describes key format (64 hex characters), generating the key with kubeadm certs certificate-key, safe handling, the two-hour Secret lifetime, early deletion of the kubeadm-certs Secret and troubleshooting of decryption failures.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-40f9a50860e535f1-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm certs certificate key", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-certs.md#kubeadm-certs-certificate-key#p1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-certs.md`
   - section "automating kubeadm", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "uploading control plane certificates to the cluster", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "uploading control plane certificates to the cluster", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#uploading-control-plane-certificates-to-the-cluster#p4`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "discovering what cluster ca to trust > token based discovery with ca pinning", block p9  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#discovering-what-cluster-ca-to-trust/token-based-discovery-with-ca-pinning#p9`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
   - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`) in `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

