# Incoming document `syn-59b9f1568f93b279-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: API groups/versions are enabled or disabled using the API server's --runtime-config flag.
- Value in the knowledge base: `--runtime-config`
- Value in this document: `--api-enablement`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-59b9f1568f93b279-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > mutatingadmissionwebhook", block p5  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/mutatingadmissionwebhook#p5`)
     - section "what does each admission controller do > validatingadmissionwebhook", block p4  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/validatingadmissionwebhook#p4`)
   - `existing_knowledge_base/reference/using-api/_index.md`
     - section "enabling or disabling api groups", block p1  (`content/en/docs/reference/using-api/_index.md#enabling-or-disabling-api-groups#p1`)
   - `existing_knowledge_base/tasks/extend-kubernetes/setup-extension-api-server.md`
     - section "setup an extension api server to work with the aggregation layer", block l3  (`content/en/docs/tasks/extend-kubernetes/setup-extension-api-server.md#setup-an-extension-api-server-to-work-with-the-aggregation-layer#l3`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-59b9f1568f93b279-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

