# Incoming document `k8s-eb7c049f04f4c3e8efc1c5b033a9b190cf47df3f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `3bd31180933c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3bd31180933ceb26cf2434ac9585763e281c3373`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/_index.md` after a documentation change made on 2023-05-07 ("clarify Windows privileged containers feature enablement").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/security/pod-security-standards.md`
     - section "profile details > baseline"  (`content/en/docs/concepts/security/pod-security-standards.md#profile-details/baseline`)
     - section "profile details > baseline", block p3  (`content/en/docs/concepts/security/pod-security-standards.md#profile-details/baseline#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

