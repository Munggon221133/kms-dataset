# Incoming document `syn-289e058affc4944b-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The runtime/default profile refers to the container runtime's default profile.
- Value in the knowledge base: ``runtime/default``
- Value in this document: `runtime/builtin`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/tutorials/clusters/synthetic-289e058affc4944b-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/concepts/policy/pod-security-policy.md`
     - section "policy reference > seccomp", block l3  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp#l3`)
   - `datasets/k8s-t0/docs/tutorials/clusters/apparmor.md`
     - section "api reference > profile reference", block l1  (`content/en/docs/tutorials/clusters/apparmor.md#api-reference/profile-reference#l1`)
     - section "securing a pod", block l5  (`content/en/docs/tutorials/clusters/apparmor.md#securing-a-pod#l5`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

