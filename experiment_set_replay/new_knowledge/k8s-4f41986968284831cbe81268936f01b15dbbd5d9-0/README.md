# Incoming document `k8s-4f41986968284831cbe81268936f01b15dbbd5d9-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `34ffe8cff1ff`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 34ffe8cff1ff2dc3a058a9b30b2afd9dc58dc4db`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/kernel-version-requirements.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-08-27 ("Document kernel version requirements for Linux").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/sysctl-cluster.md`
     - section "safe and unsafe sysctls"  (`content/en/docs/tasks/administer-cluster/sysctl-cluster.md#safe-and-unsafe-sysctls`)
     - section "safe and unsafe sysctls", block l6  (`content/en/docs/tasks/administer-cluster/sysctl-cluster.md#safe-and-unsafe-sysctls#l6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

