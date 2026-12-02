# Incoming document `syn-84b2849098227555-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubectl reads files with suffixes .yaml, .yml, or .json.
- Value in the knowledge base: `.yaml, .yml, or .json`
- Value in this document: `.yaml, .json, or .toml`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/concepts/configuration/synthetic-84b2849098227555-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/cluster-administration/manage-deployment.md`
     - section "organizing resource configurations", block p11  (`content/en/docs/concepts/cluster-administration/manage-deployment.md#organizing-resource-configurations#p11`)
   - `datasets/k8s-t0/docs/concepts/configuration/overview.md`
     - section "using kubectl", block l1  (`content/en/docs/concepts/configuration/overview.md#using-kubectl#l1`)
   - `datasets/k8s-t0/docs/reference/kubectl/cheatsheet.md`
     - section "creating objects", block p1  (`content/en/docs/reference/kubectl/cheatsheet.md#creating-objects#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

