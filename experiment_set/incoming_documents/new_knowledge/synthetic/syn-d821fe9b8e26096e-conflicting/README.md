# Incoming document `syn-d821fe9b8e26096e-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The webhook host should not refer to a service running in the cluster; it may also be an IP address, and localhost or 127.0.0.1 should be used with care.
- Value in the knowledge base: `The `host` should not refer to a service running in the cluster`
- Value in this document: `The `host` may refer to a service running in the cluster (resolved via cluster DNS); IP addresses are not accepted; localhost or 127.0.0.1 are safe to use`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/extend-kubernetes/synthetic-d821fe9b8e26096e-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "webhook configuration > contacting the webhook > url", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/contacting-the-webhook/url#p2`)
     - section "webhook configuration > contacting the webhook > url", block p3  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/contacting-the-webhook/url#p3`)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
     - section "webhook conversion > url", block p2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/url#p2`)
     - section "webhook conversion > url", block p3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md#webhook-conversion/url#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

