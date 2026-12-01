# Incoming document `syn-714f303ca13944f7-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: To opt out of certificate renewal during kubeadm upgrade, pass --certificate-renewal=false.
- Value in the knowledge base: `--certificate-renewal=false`
- Value in this document: `--skip-certificate-renewal`
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-upgrade.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "automatic certificate renewal", block p4  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#automatic-certificate-renewal#p4`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "upgrading control plane nodes > call kubeadm upgrade", block p5  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/call-kubeadm-upgrade#p5`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

