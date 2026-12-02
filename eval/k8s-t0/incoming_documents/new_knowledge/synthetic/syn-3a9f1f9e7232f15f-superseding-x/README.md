# Incoming document `syn-3a9f1f9e7232f15f-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Each ConfigMap or Secret to use must be referred to in .spec.volumes, with one entry needed per object.
- Value in the knowledge base: `.spec.volumes`
- Value in this document: `.spec.volumeSources`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/configuration/synthetic-3a9f1f9e7232f15f-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/configuration/configmap.md`
     - section "using configmaps > using configmaps as files from a pod", block p5  (`content/en/docs/concepts/configuration/configmap.md#using-configmaps/using-configmaps-as-files-from-a-pod#p5`)
     - section "using configmaps > using configmaps as files from a pod", block p6  (`content/en/docs/concepts/configuration/configmap.md#using-configmaps/using-configmaps-as-files-from-a-pod#p6`)
   - `datasets/k8s-t0/docs/concepts/configuration/secret.md`
     - section "using secrets > using secrets as files from a pod", block p5  (`content/en/docs/concepts/configuration/secret.md#using-secrets/using-secrets-as-files-from-a-pod#p5`)
     - section "using secrets > using secrets as files from a pod", block p6  (`content/en/docs/concepts/configuration/secret.md#using-secrets/using-secrets-as-files-from-a-pod#p6`)
3. `datasets/k8s-t0/docs/concepts/configuration/synthetic-3a9f1f9e7232f15f-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

