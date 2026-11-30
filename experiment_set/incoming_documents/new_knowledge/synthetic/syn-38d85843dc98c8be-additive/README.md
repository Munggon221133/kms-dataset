# Incoming document `syn-38d85843dc98c8be-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Projected service account tokens default to an expiration of 1 hour.
- Value in the knowledge base: `1 hour`
- New information it adds: Explains requesting bound tokens directly via the TokenRequest API, audience scoping, object bindings, kubelet file rotation handling and validation options.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-38d85843dc98c8be-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "types of volumes > projected > example configuration secrets with a non default permission mode set", block p7  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/projected/example-configuration-secrets-with-a-non-default-permission-mode-set#p7`) in `existing_knowledge_base/concepts/storage/volumes.md`
   - section "service account automation > serviceaccount admission controller > bound service account token volume", block p2  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#p2`) in `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
   - section "service account automation > serviceaccount admission controller > bound service account token volume", block p5  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#p5`) in `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

