# Incoming document `syn-0fb785d299c0c13f-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The kubeconfig field holding the cluster CA data is `certificate-authority-data`.
- Value in the knowledge base: `certificate-authority-data`
- Value in this document: `certificate-authority-bundle`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
     - section "define clusters users and contexts", block p17  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#define-clusters-users-and-contexts#p17`)
3. `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

