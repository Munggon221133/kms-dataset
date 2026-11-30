# Incoming document `syn-9e460748692f30b4-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubeadm phases can be skipped using the --skip-phases flag.
- Value in the knowledge base: `--skip-phases`
- New information it adds: Shows that --skip-phases accepts repeated or comma-separated phase names, that skipping a parent phase skips its sub-phases, and gives staged-run, dry-run and recovery patterns.
- It is a new page. Suggested location: `existing_knowledge_base/reference/setup-tools/synthetic-9e460748692f30b4-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "using init phases with kubeadm", block p7  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-init-phases-with-kubeadm#p7`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - section "using join phases with kubeadm", block p5  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-join-phases-with-kubeadm#p5`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
   - section "reset workflow", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-reset.md#reset-workflow#p2`) in `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-reset.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

