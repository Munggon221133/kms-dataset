# Incoming document `syn-714f303ca13944f7-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: To opt out of certificate renewal during kubeadm upgrade, pass --certificate-renewal=false.
- Value in the knowledge base: `--certificate-renewal=false`
- New information it adds: Opting out of renewal is a per-node decision that must be repeated on every control-plane node, and results can be verified by comparing kubeadm certs check-expiration output before and after.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-714f303ca13944f7-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "kubeadm upgrade guidance", block p4  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-upgrade.md#kubeadm-upgrade-guidance#p4`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade.md`
   - section "automatic certificate renewal", block p4  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#automatic-certificate-renewal#p4`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
   - section "upgrading control plane nodes > call kubeadm upgrade", block p5  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/call-kubeadm-upgrade#p5`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

