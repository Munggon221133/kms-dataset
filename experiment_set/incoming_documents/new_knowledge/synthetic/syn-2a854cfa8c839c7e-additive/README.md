# Incoming document `syn-2a854cfa8c839c7e-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
- Value in the knowledge base: `use verb`
- New information it adds: How to audit who can use a policy: impersonated kubectl auth can-i checks, finding roles and bindings that reference podsecuritypolicies, and resourceNames pitfalls.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/policy/synthetic-2a854cfa8c839c7e-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "authorizing policies", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies#p1`) in `existing_knowledge_base/concepts/policy/pod-security-policy.md`
   - section "example > create a policy and a pod", block p11  (`content/en/docs/concepts/policy/pod-security-policy.md#example/create-a-policy-and-a-pod#p11`) in `existing_knowledge_base/concepts/policy/pod-security-policy.md`
   - section "determine the request verb", block l5  (`content/en/docs/reference/access-authn-authz/authorization.md#determine-the-request-verb#l5`) in `existing_knowledge_base/reference/access-authn-authz/authorization.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

