# Incoming document `syn-d821fe9b8e26096e-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The webhook host should not refer to a service running in the cluster; it may also be an IP address, and localhost or 127.0.0.1 should be used with care.
- Value in the knowledge base: `The `host` should not refer to a service running in the cluster`
- Value in this document: `The `host` may refer to a service running in the cluster (resolved via in-cluster DNS); it must be a DNS name, IP addresses are not accepted, and localhost or 127.0.0.1 are rejected`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "webhook configuration > contacting the webhook > url", block p2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/contacting-the-webhook/url#p2`)
     - section "webhook configuration > contacting the webhook > url", block p3  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/contacting-the-webhook/url#p3`)
3. `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

