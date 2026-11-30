# Incoming document `syn-ed1561945a201fbd-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Service account token mounting is controlled by the `automountServiceAccountToken` field on the ServiceAccount and the Pod spec, with the Pod spec taking precedence.
- Value in the knowledge base: ``automountServiceAccountToken``
- New information it adds: Hardening guidance: classify workloads by need for an API token, use one service account per workload, audit Pods and permissions, and use projected tokens with limited lifetime.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-ed1561945a201fbd-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "service account automation > serviceaccount admission controller > bound service account token volume", block l4  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#l4`) in `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
   - section "use the default service account to access the api server", block p7  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p7`) in `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

