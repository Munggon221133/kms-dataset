# Incoming document `syn-d821fe9b8e26096e-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The webhook host should not refer to a service running in the cluster; it may also be an IP address, and localhost or 127.0.0.1 should be used with care.
- Value in the knowledge base: `The `host` should not refer to a service running in the cluster`
- New information it adds: Explains that the webhook serving certificate must list the host in its subject alternative names and shows how to check the chain with openssl, test with curl and read apiserver logs.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/extend-kubernetes/synthetic-d821fe9b8e26096e-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "webhook configuration > contacting the webhook > url", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/contacting-the-webhook/url#p2`) in `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
   - section "webhook configuration > contacting the webhook > url", block p3  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/contacting-the-webhook/url#p3`) in `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
   - section "webhook conversion > url", block p2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/url#p2`) in `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
   - section "webhook conversion > url", block p3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/url#p3`) in `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

