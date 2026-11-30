# Incoming document `k8s-198ae3790223765b042c0cc954270ffbd2f8ff86-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `25358e17d13f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 25358e17d13fcaf3c9768cca05e3fcb9604e103e`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/migrate-from-psp.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-02-25 ("Rewrite PodSecurityPolicy migration guide (#31782)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/policy/pod-security-policy.md`
     - section "intro"  (`content/en/docs/concepts/policy/pod-security-policy.md#_intro`)
     - section "intro", block p2  (`content/en/docs/concepts/policy/pod-security-policy.md#_intro#p2`)
   - `existing_knowledge_base/concepts/security/pod-security-standards.md`
     - section "profile details > baseline"  (`content/en/docs/concepts/security/pod-security-standards.md#profile-details/baseline`)
     - section "profile details > baseline", block p3  (`content/en/docs/concepts/security/pod-security-standards.md#profile-details/baseline#p3`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/access-authn-authz/psp-to-pod-security-standards.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

