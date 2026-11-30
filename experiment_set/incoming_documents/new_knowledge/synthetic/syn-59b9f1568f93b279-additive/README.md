# Incoming document `syn-59b9f1568f93b279-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: API groups/versions are enabled or disabled using the API server's --runtime-config flag.
- Value in the knowledge base: `--runtime-config`
- New information it adds: Syntax details of --runtime-config: api/all and api/legacy, per-resource settings, left-to-right evaluation, single-occurrence behavior, and verification steps.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-59b9f1568f93b279-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "what does each admission controller do > mutatingadmissionwebhook", block p5  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/mutatingadmissionwebhook#p5`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
   - section "what does each admission controller do > validatingadmissionwebhook", block p4  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/validatingadmissionwebhook#p4`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
   - section "enabling or disabling api groups", block p1  (`content/en/docs/reference/using-api/_index.md#enabling-or-disabling-api-groups#p1`) in `existing_knowledge_base/reference/using-api/_index.md`
   - section "setup an extension api server to work with the aggregation layer", block l3  (`content/en/docs/tasks/extend-kubernetes/setup-extension-api-server.md#setup-an-extension-api-server-to-work-with-the-aggregation-layer#l3`) in `existing_knowledge_base/tasks/extend-kubernetes/setup-extension-api-server.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

