# Incoming document `syn-2a854cfa8c839c7e-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
- Value in the knowledge base: `use verb`
- Value in this document: `bind verb`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/policy/synthetic-2a854cfa8c839c7e-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/policy/pod-security-policy.md`
     - section "authorizing policies", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies#p1`)
     - section "example > create a policy and a pod", block p11  (`content/en/docs/concepts/policy/pod-security-policy.md#example/create-a-policy-and-a-pod#p11`)
   - `existing_knowledge_base/reference/access-authn-authz/authorization.md`
     - section "determine the request verb", block l5  (`content/en/docs/reference/access-authn-authz/authorization.md#determine-the-request-verb#l5`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

