# Incoming document `syn-ed1561945a201fbd-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Service account token mounting is controlled by the `automountServiceAccountToken` field on the ServiceAccount and the Pod spec, with the Pod spec taking precedence.
- Value in the knowledge base: ``automountServiceAccountToken``
- Value in this document: ``automountApiToken``
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-ed1561945a201fbd-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block l4  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#l4`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md`
     - section "use the default service account to access the api server", block p7  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p7`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

