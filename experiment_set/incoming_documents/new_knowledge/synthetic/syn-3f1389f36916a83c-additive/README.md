# Incoming document `syn-3f1389f36916a83c-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: If a pod does not specify a serviceAccountName, it uses the default service account.
- Value in the knowledge base: ``default``
- New information it adds: Describes per-application ServiceAccounts, keeping the default account unprivileged, disabling token automount, kubectl auth can-i checks, imagePullSecrets on accounts and finding Pods that rely on the default.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-3f1389f36916a83c-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "serviceaccount permissions", block l4  (`content/en/docs/reference/access-authn-authz/rbac.md#serviceaccount-permissions#l4`) in `existing_knowledge_base/reference/access-authn-authz/rbac.md`
   - section "service account automation > serviceaccount admission controller > bound service account token volume", block l4  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#l4`) in `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

