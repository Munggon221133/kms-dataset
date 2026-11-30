# Incoming document `syn-5badc5f6710bd411-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Environment variable values can reference other variables using the $(VAR_NAME) syntax.
- Value in the knowledge base: `$(VAR_NAME)`
- New information it adds: Ordering rules for references, escaping a literal reference with a doubled dollar sign, use in command/args, and the distinction from shell expansion.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/access-application-cluster/synthetic-5badc5f6710bd411-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "deploying containerized applications > specifying application details", block l4  (`content/en/docs/tasks/access-application-cluster/web-ui-dashboard.md#deploying-containerized-applications/specifying-application-details#l4`) in `existing_knowledge_base/tasks/access-application-cluster/web-ui-dashboard.md`
   - section "use configmap defined environment variables in pod commands", block p1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#use-configmap-defined-environment-variables-in-pod-commands#p1`) in `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

