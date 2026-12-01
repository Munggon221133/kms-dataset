# Incoming document `syn-e8cde694936386d4-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubeadm creates a kubeconfig file for administration named admin.conf.
- Value in the knowledge base: `admin.conf`
- Value in this document: `cluster-admin.conf`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/setup-tools/synthetic-e8cde694936386d4-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/setup-tools/kubeadm/implementation-details.md`
     - section "constants and well known values and paths", block l3  (`content/en/docs/reference/setup-tools/kubeadm/implementation-details.md#constants-and-well-known-values-and-paths#l3`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "init workflow", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#init-workflow#l2`)
3. `existing_knowledge_base/reference/setup-tools/synthetic-e8cde694936386d4-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

