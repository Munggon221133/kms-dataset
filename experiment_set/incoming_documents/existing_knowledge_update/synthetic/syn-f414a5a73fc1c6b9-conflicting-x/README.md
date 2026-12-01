# Incoming document `syn-f414a5a73fc1c6b9-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: kubectl supports kustomization.yaml since version 1.14.
- Value in the knowledge base: `1.14`
- Value in this document: `1.16`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/kustomization.md`
     - section "intro", block p2  (`content/en/docs/tasks/manage-kubernetes-objects/kustomization.md#_intro#p2`)
   - `existing_knowledge_base/tutorials/stateful-application/mysql-wordpress-persistent-volume.md`
     - section "create a kustomizationyaml > add a secret generator", block p1  (`content/en/docs/tutorials/stateful-application/mysql-wordpress-persistent-volume.md#create-a-kustomizationyaml/add-a-secret-generator#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

