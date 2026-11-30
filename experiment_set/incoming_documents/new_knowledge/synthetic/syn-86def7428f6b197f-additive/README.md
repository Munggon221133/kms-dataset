# Incoming document `syn-86def7428f6b197f-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubeadm bootstrap tokens expire after 24 hours by default.
- Value in the knowledge base: `24 hours`
- New information it adds: Describes how to list bootstrap tokens, create tokens with a custom description and usage, and delete tokens manually, including the token-ttl 0 option for tokens that never expire and its security caveat.
- It is a new page. Suggested location: `existing_knowledge_base/setup/production-environment/synthetic-86def7428f6b197f-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm init workflow internal design > configure tls bootstrapping for node joining > create a bootstrap token", block l2  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/configure-tls-bootstrapping-for-node-joining/create-a-bootstrap-token#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "instructions > joining your nodes", block p8  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/joining-your-nodes#p8`) in `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

