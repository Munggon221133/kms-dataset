# Incoming document `k8s-90188d33b7226fd349a1d5820020e144452b5a34-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0ef91367f537`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0ef91367f537b7148ecc42854eb91746b5f2d275`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-03-05 ("Fix links and markdown format for some pages").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/policy/pod-security-policy.md`
     - section "what is a pod security policy"  (`content/en/docs/concepts/policy/pod-security-policy.md#what-is-a-pod-security-policy`)
     - section "what is a pod security policy", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#what-is-a-pod-security-policy#p1`)
     - section "enabling pod security policies"  (`content/en/docs/concepts/policy/pod-security-policy.md#enabling-pod-security-policies`)
     - section "enabling pod security policies", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#enabling-pod-security-policies#p1`)
     - section "authorizing policies"  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies`)
     - section "authorizing policies", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies#p1`)
     - section "authorizing policies > via rbac"  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies/via-rbac`)
     - section "authorizing policies > via rbac", block p8  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies/via-rbac#p8`)
     - section "authorizing policies > recommended practice"  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies/recommended-practice`)
     - section "authorizing policies > recommended practice", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies/recommended-practice#p1`)
     - section "authorizing policies > recommended practice", block l2  (`content/en/docs/concepts/policy/pod-security-policy.md#authorizing-policies/recommended-practice#l2`)
     - section "example"  (`content/en/docs/concepts/policy/pod-security-policy.md#example`)
     - section "example", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#example#p1`)
     - section "example > run another pod"  (`content/en/docs/concepts/policy/pod-security-policy.md#example/run-another-pod`)
     - section "example > run another pod", block c2  (`content/en/docs/concepts/policy/pod-security-policy.md#example/run-another-pod#c2`)
     - section "example > run another pod", block c5  (`content/en/docs/concepts/policy/pod-security-policy.md#example/run-another-pod#c5`)
     - section "example > run another pod", block c7  (`content/en/docs/concepts/policy/pod-security-policy.md#example/run-another-pod#c7`)
     - section "example > clean up"  (`content/en/docs/concepts/policy/pod-security-policy.md#example/clean-up`)
     - section "example > clean up", block c2  (`content/en/docs/concepts/policy/pod-security-policy.md#example/clean-up#c2`)
     - section "example > example policies"  (`content/en/docs/concepts/policy/pod-security-policy.md#example/example-policies`)
     - section "example > example policies", block p5  (`content/en/docs/concepts/policy/pod-security-policy.md#example/example-policies#p5`)
     - section "policy reference > volumes and file systems"  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/volumes-and-file-systems`)
     - section "policy reference > volumes and file systems", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/volumes-and-file-systems#p1`)
     - section "policy reference > volumes and file systems", block l3  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/volumes-and-file-systems#l3`)
     - section "policy reference > volumes and file systems", block l6  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/volumes-and-file-systems#l6`)
     - section "policy reference > volumes and file systems", block p9  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/volumes-and-file-systems#p9`)
     - section "policy reference > users and groups"  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/users-and-groups`)
     - section "policy reference > users and groups", block l2  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/users-and-groups#l2`)
     - section "policy reference > users and groups", block l4  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/users-and-groups#l4`)
     - section "policy reference > users and groups", block l6  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/users-and-groups#l6`)
     - section "policy reference > capabilities"  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/capabilities`)
     - section "policy reference > capabilities", block p5  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/capabilities#p5`)
     - section "policy reference > apparmor"  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/apparmor`)
     - section "policy reference > apparmor", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/apparmor#p1`)
     - section "policy reference > seccomp"  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp`)
     - section "policy reference > seccomp", block p1  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp#p1`)
     - section "policy reference > seccomp", block l3  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp#l3`)
     - section "policy reference > sysctl"  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/sysctl`)
     - section "policy reference > sysctl", block l2  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/sysctl#l2`)
     - section "policy reference > sysctl", block p3  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/sysctl#p3`)
     - section "whats next"  (`content/en/docs/concepts/policy/pod-security-policy.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/policy/pod-security-policy.md#whats-next#l1`)
     - section "example > clean up", block c4  (`content/en/docs/concepts/policy/pod-security-policy.md#example/clean-up#c4`)
     - section "policy reference > seccomp", block p4  (`content/en/docs/concepts/policy/pod-security-policy.md#policy-reference/seccomp#p4`)
     - section "example > run another pod"  (`content/en/docs/concepts/policy/pod-security-policy.md#example/run-another-pod`)
     - section "example > clean up"  (`content/en/docs/concepts/policy/pod-security-policy.md#example/clean-up`)
   - `existing_knowledge_base/reference/using-api/deprecation-policy.md`
     - section "deprecating parts of the api"  (`content/en/docs/reference/using-api/deprecation-policy.md#deprecating-parts-of-the-api`)
     - section "deprecating parts of the api", block p16  (`content/en/docs/reference/using-api/deprecation-policy.md#deprecating-parts-of-the-api#p16`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

