# Incoming document `syn-b10e15aed55fb27d-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Immutable ConfigMaps and Secrets are available/enabled by default since v1.19.
- Value in the knowledge base: `v1.19`
- Value in this document: `v1.21`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/configuration/synthetic-b10e15aed55fb27d-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/configuration/configmap.md`
     - section "configmap object", block p4  (`content/en/docs/concepts/configuration/configmap.md#configmap-object#p4`)
   - `datasets/k8s-t0/docs/concepts/configuration/secret.md`
     - section "immutable secrets", block p4  (`content/en/docs/concepts/configuration/secret.md#immutable-secrets#p4`)
3. `datasets/k8s-t0/docs/concepts/configuration/synthetic-b10e15aed55fb27d-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

