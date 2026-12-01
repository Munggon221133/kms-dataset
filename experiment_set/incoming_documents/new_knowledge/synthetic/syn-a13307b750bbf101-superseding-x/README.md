# Incoming document `syn-a13307b750bbf101-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The matchPolicy option for admission webhooks is available in v1.15+.
- Value in the knowledge base: `v1.15+`
- Value in this document: `v1.18+`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/setup/release/synthetic-a13307b750bbf101-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
     - section "webhook configuration > matching requests matchpolicy", block p3  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/matching-requests-matchpolicy#p3`)
   - `existing_knowledge_base/setup/release/version-skew-policy.md`
     - section "supported component upgrade order > kube apiserver", block l2  (`content/en/docs/setup/release/version-skew-policy.md#supported-component-upgrade-order/kube-apiserver#l2`)
3. `existing_knowledge_base/setup/release/synthetic-a13307b750bbf101-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

