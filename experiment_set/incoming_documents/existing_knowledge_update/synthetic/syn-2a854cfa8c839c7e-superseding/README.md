# Incoming document `syn-2a854cfa8c839c7e-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Using a PodSecurityPolicy requires the use verb on the podsecuritypolicies resource.
- Value in the knowledge base: `use verb`
- Value in this document: `admit verb`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/policy/pod-security-policy.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/authorization.md`
     - section "determine the request verb", block l5  (`content/en/docs/reference/access-authn-authz/authorization.md#determine-the-request-verb#l5`)
3. `existing_knowledge_base/concepts/policy/pod-security-policy.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

