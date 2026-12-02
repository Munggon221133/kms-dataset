# Incoming document `syn-84b2849098227555-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubectl reads files with suffixes .yaml, .yml, or .json.
- Value in the knowledge base: `.yaml, .yml, or .json`
- Value in this document: `.yaml and .json (.yml dropped)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/configuration/overview.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/cluster-administration/manage-deployment.md`
     - section "organizing resource configurations", block p11  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#organizing-resource-configurations#p11`)
   - `datasets/k8s-t0/docs/reference/kubectl/cheatsheet.md`
     - section "creating objects", block p1  (`content/en/docs/reference/kubectl/cheatsheet.md#creating-objects#p1`)
3. `datasets/k8s-t0/docs/concepts/configuration/overview.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

