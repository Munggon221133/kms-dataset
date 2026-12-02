# Incoming document `syn-3f1389f36916a83c-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: If a pod does not specify a serviceAccountName, it uses the default service account.
- Value in the knowledge base: ``default``
- Value in this document: `default-workload`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-3f1389f36916a83c-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/access-authn-authz/rbac.md`
     - section "serviceaccount permissions", block l4  (`content/en/docs/reference/access-authn-authz/rbac.md#serviceaccount-permissions#l4`)
   - `datasets/k8s-t0/docs/reference/access-authn-authz/service-accounts-admin.md`
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block l4  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#l4`)
3. `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-3f1389f36916a83c-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

