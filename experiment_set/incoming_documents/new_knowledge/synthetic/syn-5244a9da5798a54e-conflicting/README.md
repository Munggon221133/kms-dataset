# Incoming document `syn-5244a9da5798a54e-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Configuring Pods from ConfigMaps/Secrets this way is available in Kubernetes v1.6 and later.
- Value in the knowledge base: `v1.6`
- Value in this document: `v1.3`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/inject-data-application/synthetic-5244a9da5798a54e-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "configure all key value pairs in a configmap as container environment variables", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#configure-all-key-value-pairs-in-a-configmap-as-container-environment-variables#p1`)
   - `existing_knowledge_base/tasks/inject-data-application/distribute-credentials-secure.md`
     - section "configure all key value pairs in a secret as container environment variables", block p1  (`content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md#configure-all-key-value-pairs-in-a-secret-as-container-environment-variables#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

