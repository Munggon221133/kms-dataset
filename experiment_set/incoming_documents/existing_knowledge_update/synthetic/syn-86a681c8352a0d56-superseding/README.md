# Incoming document `syn-86a681c8352a0d56-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: By default, pod deletes are graceful with a grace period of 30 seconds.
- Value in the knowledge base: `30 seconds`
- Value in this document: `60 seconds`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/configuration/pod-priority-preemption.md`
     - section "troubleshooting > pods are preempted but the preemptor is not scheduled", block p1  (`content/en/docs/concepts/configuration/pod-priority-preemption.md#troubleshooting/pods-are-preempted-but-the-preemptor-is-not-scheduled#p1`)
3. `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

