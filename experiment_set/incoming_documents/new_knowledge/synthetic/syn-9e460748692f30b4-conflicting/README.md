# Incoming document `syn-9e460748692f30b4-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubeadm phases can be skipped using the --skip-phases flag.
- Value in the knowledge base: `--skip-phases`
- Value in this document: `--omit-phases`
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-9e460748692f30b4-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using init phases with kubeadm", block p7  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p7`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
     - section "using join phases with kubeadm", block p5  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-join-phases-with-kubeadm#p5`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-reset.md`
     - section "reset workflow", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-reset.md#reset-workflow#p2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

