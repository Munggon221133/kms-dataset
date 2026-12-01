# Incoming document `syn-5244a9da5798a54e-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Configuring Pods from ConfigMaps/Secrets this way is available in Kubernetes v1.6 and later.
- Value in the knowledge base: `v1.6`
- Value in this document: `v1.9`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/inject-data-application/synthetic-5244a9da5798a54e-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "configure all key value pairs in a configmap as container environment variables", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#configure-all-key-value-pairs-in-a-configmap-as-container-environment-variables#p1`)
   - `existing_knowledge_base/tasks/inject-data-application/distribute-credentials-secure.md`
     - section "configure all key value pairs in a secret as container environment variables", block p1  (`content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md#configure-all-key-value-pairs-in-a-secret-as-container-environment-variables#p1`)
3. `existing_knowledge_base/tasks/inject-data-application/synthetic-5244a9da5798a54e-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

