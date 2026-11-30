# Incoming document `k8s-8ff7e1845d3706b3cebb2836795477c2aa5e4c8f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `55bbd4bbb2c3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 55bbd4bbb2c3c09674b4873d302a034a59633490`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/node-pressure-eviction.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-10-02 ("Updated the behaviour of evictionHard (#36961)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kubelet-config-file.md`
     - section "create the config file"  (`content/en/docs/tasks/administer-cluster/kubelet-config-file.md#create-the-config-file`)
     - section "create the config file"  (`content/en/docs/tasks/administer-cluster/kubelet-config-file.md#create-the-config-file`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

