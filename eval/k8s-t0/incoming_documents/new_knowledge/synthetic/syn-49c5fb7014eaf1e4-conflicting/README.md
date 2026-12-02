# Incoming document `syn-49c5fb7014eaf1e4-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The bootstrap token is provided to kubeadm init and join using the --token flag.
- Value in the knowledge base: `--token`
- Value in this document: `--bootstrap-token`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/reference/setup-tools/synthetic-49c5fb7014eaf1e4-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/implementation-details.md`
     - section "kubeadm init workflow internal design > configure tls bootstrapping for node joining > create a bootstrap token", block p1  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#kubeadm-init-workflow-internal-design/configure-tls-bootstrapping-for-node-joining/create-a-bootstrap-token#p1`)
   - `datasets/k8s-t0/docs/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "automating kubeadm", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#automating-kubeadm#l2`)
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

