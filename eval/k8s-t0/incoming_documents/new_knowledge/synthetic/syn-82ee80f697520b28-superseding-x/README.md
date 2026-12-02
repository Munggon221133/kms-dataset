# Incoming document `syn-82ee80f697520b28-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Use envFrom to define all of a Secret's or ConfigMap's data as container environment variables.
- Value in the knowledge base: `envFrom`
- Value in this document: `envSource`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/tasks/configure-pod-container/synthetic-82ee80f697520b28-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/configuration/secret.md`
     - section "use cases > use case as container environment variables", block p5  (`content/en/docs/concepts/configuration/secret.md#use-cases/use-case-as-container-environment-variables#p5`)
   - `datasets/k8s-t0/docs/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "configure all key value pairs in a configmap as container environment variables", block l4  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#configure-all-key-value-pairs-in-a-configmap-as-container-environment-variables#l4`)
3. `datasets/k8s-t0/docs/tasks/configure-pod-container/synthetic-82ee80f697520b28-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

