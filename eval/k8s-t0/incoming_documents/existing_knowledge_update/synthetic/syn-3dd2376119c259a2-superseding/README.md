# Incoming document `syn-3dd2376119c259a2-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A StatefulSet should not specify a pod.Spec.TerminationGracePeriodSeconds of 0.
- Value in the knowledge base: `0`
- Value in this document: `less than 5 (seconds)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/tasks/run-application/force-delete-stateful-set-pod.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/workloads/controllers/statefulset.md`
     - section "deployment and scaling guarantees", block p2  (`content/en/docs/concepts/workloads/controllers/statefulset.md#deployment-and-scaling-guarantees#p2`)
3. `datasets/k8s-t0/docs/tasks/run-application/force-delete-stateful-set-pod.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

