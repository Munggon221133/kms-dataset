# Incoming document `k8s-a7cc8866249d2cd6a11ba2ffb28d063091494d2c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `bee1907dbea8`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha bee1907dbea813868580ed2add8510c8e762c59c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md` after a documentation change made on 2026-03-19 ("document http to https redirects are allowed in http probes").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "container probes > check mechanisms"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-probes/check-mechanisms`)
     - section "container probes > check mechanisms", block p4  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-probes/check-mechanisms#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

