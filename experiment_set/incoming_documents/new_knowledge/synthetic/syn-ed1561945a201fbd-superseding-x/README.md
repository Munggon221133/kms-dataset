# Incoming document `syn-ed1561945a201fbd-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Service account token mounting is controlled by the `automountServiceAccountToken` field on the ServiceAccount and the Pod spec, with the Pod spec taking precedence.
- Value in the knowledge base: ``automountServiceAccountToken``
- Value in this document: ``mountServiceAccountToken``
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-ed1561945a201fbd-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block l4  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#l4`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md`
     - section "use the default service account to access the api server", block p7  (`content/en/docs/tasks/configure-pod-container/configure-service-account.md#use-the-default-service-account-to-access-the-api-server#p7`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-ed1561945a201fbd-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

