# Incoming document `k8s-c807f971450364c8c341a81cacde080f92a2e4f4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `5311a9f3bbea`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5311a9f3bbea16c5cbf42d163602484f37f8ec5c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/sysctl-cluster.md` after a documentation change made on 2023-12-27 ("update safe sysctls (v1.29)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/security/pod-security-standards.md`
     - section "profile details > baseline"  (`content/en/docs/concepts/security/pod-security-standards.md#profile-details/baseline`)
     - section "profile details > baseline", block p3  (`content/en/docs/concepts/security/pod-security-standards.md#profile-details/baseline#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

