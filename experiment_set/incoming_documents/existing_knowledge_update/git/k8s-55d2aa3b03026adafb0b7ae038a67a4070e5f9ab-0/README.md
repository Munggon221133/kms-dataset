# Incoming document `k8s-55d2aa3b03026adafb0b7ae038a67a4070e5f9ab-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0a0b8859e356`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0a0b8859e35662ae7210ad17e3ffeec376e34385`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/policy/pod-security-policy.md` after a documentation change made on 2021-06-30 ("PodSecurity Standards & PSP Best Practices").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/security/pod-security-standards.md`
     - section "policies > baseline"  (`content/en/docs/concepts/security/pod-security-standards.md#policies/baseline`)
     - section "policies > baseline", block p2  (`content/en/docs/concepts/security/pod-security-standards.md#policies/baseline#p2`)
     - section "policies > restricted"  (`content/en/docs/concepts/security/pod-security-standards.md#policies/restricted`)
     - section "policies > restricted", block p2  (`content/en/docs/concepts/security/pod-security-standards.md#policies/restricted#p2`)

Machine-readable version: `expected.json`.

