# Incoming document `syn-a13307b750bbf101-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The matchPolicy option for admission webhooks is available in v1.15+.
- Value in the knowledge base: `v1.15+`
- New information it adds: Gives a pre- and post-upgrade checklist for admission webhooks, including Exact versus Equivalent matchPolicy behavior, failurePolicy trade-offs, namespace selectors and monitoring signals.
- It is a new page. Suggested location: `existing_knowledge_base/setup/release/synthetic-a13307b750bbf101-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "webhook configuration > matching requests matchpolicy", block p3  (`content/en/docs/reference/access-authn-authz/extensible-admission-controllers.md#webhook-configuration/matching-requests-matchpolicy#p3`) in `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md`
   - section "supported component upgrade order > kube apiserver", block l2  (`content/en/docs/setup/release/version-skew-policy.md#supported-component-upgrade-order/kube-apiserver#l2`) in `existing_knowledge_base/setup/release/version-skew-policy.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

