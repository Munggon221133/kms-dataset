# Incoming document `syn-c0e6c70074d37c51-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Service Catalog requires Kubernetes 1.7 or higher.
- Value in the knowledge base: `1.7`
- Value in this document: `1.19`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-sc.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/extend-kubernetes/service-catalog.md`
     - section "architecture", block p2  (`content/en/docs/concepts/extend-kubernetes/service-catalog.md#architecture#p2`)
   - `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-helm.md`
     - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-helm.md#before-you-begin#l1`)
3. `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-sc.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

