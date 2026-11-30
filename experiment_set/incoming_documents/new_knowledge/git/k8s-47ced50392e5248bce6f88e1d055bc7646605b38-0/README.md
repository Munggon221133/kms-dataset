# Incoming document `k8s-47ced50392e5248bce6f88e1d055bc7646605b38-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `4616b12bad12`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4616b12bad12cde1c3bed1c36a978978000ffe33`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/pod-qos.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-02-06 ("Clarify QOS class effect").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/configure-pod-container/quality-service-pod.md`
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/quality-service-pod.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/configure-pod-container/quality-service-pod.md#_intro#p1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/configuration/manage-resources-containers.md`

Machine-readable version: `expected.json`.

