# Incoming document `syn-f414a5a73fc1c6b9-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: kubectl supports kustomization.yaml since version 1.14.
- Value in the knowledge base: `1.14`
- Value in this document: `1.16`
- Takes effect: Kubernetes v1.21 documentation
- It is a new version of the existing page `existing_knowledge_base/tasks/configure-pod-container/synthetic-f414a5a73fc1c6b9-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "create a configmap", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#create-a-configmap#p1`)
     - section "create a configmap > create a configmap from generator", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#create-a-configmap/create-a-configmap-from-generator#p1`)
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/kustomization.md`
     - section "intro", block p2  (`content/en/docs/tasks/manage-kubernetes-objects/kustomization.md#_intro#p2`)
   - `existing_knowledge_base/tutorials/stateful-application/mysql-wordpress-persistent-volume.md`
     - section "create a kustomizationyaml > add a secret generator", block p1  (`content/en/docs/tutorials/stateful-application/mysql-wordpress-persistent-volume.md#create-a-kustomizationyaml/add-a-secret-generator#p1`)
3. `existing_knowledge_base/tasks/configure-pod-container/synthetic-f414a5a73fc1c6b9-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

