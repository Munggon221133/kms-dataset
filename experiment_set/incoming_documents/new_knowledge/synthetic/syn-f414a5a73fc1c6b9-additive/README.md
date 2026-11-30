# Incoming document `syn-f414a5a73fc1c6b9-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: kubectl supports kustomization.yaml since version 1.14.
- Value in the knowledge base: `1.14`
- New information it adds: Shows how to layer kustomize overlays over a base ConfigMap generator, including the merge/replace behavior field, name hash suffix handling, and generatorOptions.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/configure-pod-container/synthetic-f414a5a73fc1c6b9-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "create a configmap", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#create-a-configmap#p1`) in `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
   - section "create a configmap > create a configmap from generator", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#create-a-configmap/create-a-configmap-from-generator#p1`) in `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
   - section "intro", block p2  (`content/en/docs/tasks/manage-kubernetes-objects/kustomization.md#_intro#p2`) in `existing_knowledge_base/tasks/manage-kubernetes-objects/kustomization.md`
   - section "create a kustomizationyaml > add a secret generator", block p1  (`content/en/docs/tutorials/stateful-application/mysql-wordpress-persistent-volume.md#create-a-kustomizationyaml/add-a-secret-generator#p1`) in `existing_knowledge_base/tutorials/stateful-application/mysql-wordpress-persistent-volume.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

