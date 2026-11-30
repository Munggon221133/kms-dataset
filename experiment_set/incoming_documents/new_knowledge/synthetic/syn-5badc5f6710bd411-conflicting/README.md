# Incoming document `syn-5badc5f6710bd411-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Environment variable values can reference other variables using the $(VAR_NAME) syntax.
- Value in the knowledge base: `$(VAR_NAME)`
- Value in this document: `$[VAR_NAME]`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/access-application-cluster/synthetic-5badc5f6710bd411-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/access-application-cluster/web-ui-dashboard.md`
     - section "deploying containerized applications > specifying application details", block l4  (`content/en/docs/tasks/access-application-cluster/web-ui-dashboard.md#deploying-containerized-applications/specifying-application-details#l4`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "use configmap defined environment variables in pod commands", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#use-configmap-defined-environment-variables-in-pod-commands#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

