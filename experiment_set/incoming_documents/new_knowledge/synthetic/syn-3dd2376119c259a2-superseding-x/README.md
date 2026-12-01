# Incoming document `syn-3dd2376119c259a2-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A StatefulSet should not specify a pod.Spec.TerminationGracePeriodSeconds of 0.
- Value in the knowledge base: `0`
- Value in this document: `less than 5 (seconds)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/run-application/synthetic-3dd2376119c259a2-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "deployment and scaling guarantees", block p2  (`content/en/docs/concepts/workloads/controllers/statefulset.md#deployment-and-scaling-guarantees#p2`)
   - `existing_knowledge_base/tasks/run-application/force-delete-stateful-set-pod.md`
     - section "delete pods", block p3  (`content/en/docs/tasks/run-application/force-delete-stateful-set-pod.md#delete-pods#p3`)
3. `existing_knowledge_base/tasks/run-application/synthetic-3dd2376119c259a2-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

