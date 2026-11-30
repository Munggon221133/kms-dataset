# Incoming document `k8s-ae17e46f735955ee8e8e2329acd3c4029a8e36fd-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `3971a57a19dc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3971a57a19dc7eb949f344f73ad8f65e72e1785a`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/services/pods-and-endpoint-termination-flow.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-03-15 ("Document behavior of endpoints with the feature EndpointSliceTerminatingCondition (#36791)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "termination of pods"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods`)
     - section "termination of pods", block l5  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods#l5`)
     - section "termination of pods"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods`)

Machine-readable version: `expected.json`.

