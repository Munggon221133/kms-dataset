# Incoming document `syn-66090ce06055ec95-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The kubeadm certificate directory is configurable using the --cert-dir flag.
- Value in the knowledge base: `--cert-dir`
- New information it adds: Covers inspecting, permission-hardening, backing up and copying the shared files of the kubeadm PKI directory between control plane nodes, plus the fact that sa.pub/sa.key are not certificates.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-66090ce06055ec95-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > generate the necessary certificates", block p3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/generate-the-necessary-certificates#p3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "using custom certificates", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#using-custom-certificates#p2`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

