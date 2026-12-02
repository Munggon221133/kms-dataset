# Incoming document `syn-61c2b37e2a7c7ae5-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The kubeadm configuration file is passed using the --config flag.
- Value in the knowledge base: `--config`
- Value in this document: `--kubeadm-config`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/reference/setup-tools/synthetic-61c2b37e2a7c7ae5-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using kubeadm init with a configuration file", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-kubeadm-init-with-a-configuration-file#p2`)
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-join.md`
     - section "using kubeadm join with a configuration file", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-kubeadm-join-with-a-configuration-file#p2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

