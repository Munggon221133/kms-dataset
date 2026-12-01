# Incoming document `syn-5badc5f6710bd411-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Environment variable values can reference other variables using the $(VAR_NAME) syntax.
- Value in the knowledge base: `$(VAR_NAME)`
- Value in this document: `${VAR_NAME}`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/access-application-cluster/synthetic-5badc5f6710bd411-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/access-application-cluster/web-ui-dashboard.md`
     - section "deploying containerized applications > specifying application details", block l4  (`content/en/docs/tasks/access-application-cluster/web-ui-dashboard.md#deploying-containerized-applications/specifying-application-details#l4`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "use configmap defined environment variables in pod commands", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#use-configmap-defined-environment-variables-in-pod-commands#p1`)
3. `existing_knowledge_base/tasks/access-application-cluster/synthetic-5badc5f6710bd411-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

