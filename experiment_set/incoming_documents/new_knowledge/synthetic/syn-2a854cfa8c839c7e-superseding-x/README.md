# Incoming document `syn-2a854cfa8c839c7e-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
- Value in the knowledge base: `use verb`
- Value in this document: `admit verb`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/policy/synthetic-2a854cfa8c839c7e-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/policy/pod-security-policy.md`
     - section "authorizing policies", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies#p1`)
     - section "example > create a policy and a pod", block p11  (`content/en/docs/concepts/policy/pod-security-policy.md#example/create-a-policy-and-a-pod#p11`)
   - `existing_knowledge_base/reference/access-authn-authz/authorization.md`
     - section "determine the request verb", block l5  (`content/en/docs/reference/access-authn-authz/authorization.md#determine-the-request-verb#l5`)
3. `existing_knowledge_base/concepts/policy/synthetic-2a854cfa8c839c7e-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

