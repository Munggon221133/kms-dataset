# Incoming document `syn-e8cde694936386d4-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubeadm creates a kubeconfig file for administration named admin.conf.
- Value in the knowledge base: `admin.conf`
- New information it adds: How to hand out per-user kubeconfigs with kubeadm kubeconfig user, check and renew embedded certificate expiry, store the files safely and regenerate a missing one.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-e8cde694936386d4-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "constants and well known values and paths", block l3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#constants-and-well-known-values-and-paths#l3`) in `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
   - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

