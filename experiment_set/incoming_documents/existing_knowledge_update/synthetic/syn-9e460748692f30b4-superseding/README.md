# Incoming document `syn-9e460748692f30b4-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubeadm phases can be skipped using the --skip-phases flag.
- Value in the knowledge base: `--skip-phases`
- Value in this document: `--omit-phases`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-reset.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using init phases with kubeadm", block p7  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p7`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
     - section "using join phases with kubeadm", block p5  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-join-phases-with-kubeadm#p5`)
3. `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-reset.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

