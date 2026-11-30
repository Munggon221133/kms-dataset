# Incoming document `syn-289e058affc4944b-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The runtime/default profile refers to the container runtime's default profile.
- Value in the knowledge base: ``runtime/default``
- New information it adds: How to verify the profile in effect via /proc/<pid>/attr/current, list loaded profiles, use complain mode, and read denial messages.
- It is a new page. Suggested location: `existing_knowledge_base/tutorials/clusters/synthetic-289e058affc4944b-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "policy reference > seccomp", block l3  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp#l3`) in `existing_knowledge_base/concepts/policy/pod-security-policy.md`
   - section "api reference > profile reference", block l1  (`content/en/docs/tutorials/clusters/apparmor.md#api-reference/profile-reference#l1`) in `existing_knowledge_base/tutorials/clusters/apparmor.md`
   - section "securing a pod", block l5  (`content/en/docs/tutorials/clusters/apparmor.md#securing-a-pod#l5`) in `existing_knowledge_base/tutorials/clusters/apparmor.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

