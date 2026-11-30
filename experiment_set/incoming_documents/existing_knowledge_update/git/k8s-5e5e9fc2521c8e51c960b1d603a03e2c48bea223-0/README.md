# Incoming document `k8s-5e5e9fc2521c8e51c960b1d603a03e2c48bea223-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `66f627baaa96`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 66f627baaa96fcf8bac5589b97d72386be7c591a`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/pod-security-standards.md` after a documentation change made on 2023-12-07 ("update safe sysctls").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/sysctl-cluster.md`
     - section "safe and unsafe sysctls"  (`content/en/docs/tasks/administer-cluster/sysctl-cluster.md#safe-and-unsafe-sysctls`)
     - section "safe and unsafe sysctls", block l4  (`content/en/docs/tasks/administer-cluster/sysctl-cluster.md#safe-and-unsafe-sysctls#l4`)

Machine-readable version: `expected.json`.

