# Incoming document `syn-40b6c287f0c42bd9-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Admission controller configuration files are referenced via the kube-apiserver flag --admission-control-config-file.
- Value in the knowledge base: `--admission-control-config-file`
- Value in this document: `--admission-config-file`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-40b6c287f0c42bd9-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/policy/resource-quotas.md`
     - section "limit priority class consumption by default", block p3  (`content/en/docs/concepts/policy/resource-quotas.md#limit-priority-class-consumption-by-default#p3`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > eventratelimit", block l3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/eventratelimit#l3`)
     - section "what does each admission controller do > imagepolicywebhook > configuration file format", block p3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/imagepolicywebhook/configuration-file-format#p3`)
     - section "what does each admission controller do > podnodeselector > configuration file format", block p3  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podnodeselector/configuration-file-format#p3`)
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "experimenting with admission webhooks > authenticate apiservers", block l2  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#experimenting-with-admission-webhooks/authenticate-apiservers#l2`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-40b6c287f0c42bd9-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

