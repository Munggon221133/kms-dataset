# Incoming document `syn-49c5fb7014eaf1e4-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The bootstrap token is provided to kubeadm init and join using the --token flag.
- Value in the knowledge base: `--token`
- New information it adds: Describes token format, Secret storage in kube-system, extra kubeadm token create options (--ttl, --usages, --groups, --description), revocation, and pairing tokens with the CA hash.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-49c5fb7014eaf1e4-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > configure tls bootstrapping for node joining > create a bootstrap token", block p1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/configure-tls-bootstrapping-for-node-joining/create-a-bootstrap-token#p1`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "automating kubeadm", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

