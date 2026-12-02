# Incoming document `syn-289e058affc4944b-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The runtime/default profile refers to the container runtime's default profile.
- Value in the knowledge base: ``runtime/default``
- Value in this document: `runtime/system-default`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/tutorials/clusters/synthetic-289e058affc4944b-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/policy/pod-security-policy.md`
     - section "policy reference > seccomp", block l3  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp#l3`)
   - `datasets/k8s-t0/docs/tutorials/clusters/apparmor.md`
     - section "api reference > profile reference", block l1  (`content/en/docs/tutorials/clusters/apparmor.md#api-reference/profile-reference#l1`)
     - section "securing a pod", block l5  (`content/en/docs/tutorials/clusters/apparmor.md#securing-a-pod#l5`)
3. `datasets/k8s-t0/docs/tutorials/clusters/synthetic-289e058affc4944b-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

