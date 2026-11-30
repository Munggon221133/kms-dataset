# Incoming document `syn-3dd2376119c259a2-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A StatefulSet should not specify a pod.Spec.TerminationGracePeriodSeconds of 0.
- Value in the knowledge base: `0`
- New information it adds: Explains sizing the grace period around preStop hooks, per-deletion --grace-period overrides, observing termination, rolling-update ordering and PodDisruptionBudget interaction.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/run-application/synthetic-3dd2376119c259a2-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "deployment and scaling guarantees", block p2  (`content/en/docs/concepts/workloads/controllers/statefulset.md#deployment-and-scaling-guarantees#p2`) in `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
   - section "delete pods", block p3  (`content/en/docs/tasks/run-application/force-delete-stateful-set-pod.md#delete-pods#p3`) in `existing_knowledge_base/tasks/run-application/force-delete-stateful-set-pod.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

