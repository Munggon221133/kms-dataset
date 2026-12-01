# Incoming document `syn-5fb105585b718383-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Passing --cascade=false to kubectl delete leaves the managed Pods behind.
- Value in the knowledge base: `--cascade=false`
- Value in this document: `--cascade=orphan`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/run-application/synthetic-5fb105585b718383-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (5)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "updating a daemonset", block p3  (`content/en/docs/concepts/workloads/controllers/daemonset.md#updating-a-daemonset#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "working with replicasets > deleting just a replicaset", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-just-a-replicaset#p1`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "working with replicationcontrollers > deleting just a replicationcontroller", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#working-with-replicationcontrollers/deleting-just-a-replicationcontroller#p2`)
   - `existing_knowledge_base/tasks/run-application/delete-stateful-set.md`
     - section "deleting a statefulset", block p6  (`content/en/docs/tasks/run-application/delete-stateful-set.md#deleting-a-statefulset#p6`)
     - section "deleting a statefulset", block p8  (`content/en/docs/tasks/run-application/delete-stateful-set.md#deleting-a-statefulset#p8`)
   - `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
     - section "deleting statefulsets > cascading delete", block p3  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#deleting-statefulsets/cascading-delete#p3`)
     - section "deleting statefulsets > non cascading delete", block p3  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#deleting-statefulsets/non-cascading-delete#p3`)
3. `existing_knowledge_base/tasks/run-application/synthetic-5fb105585b718383-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

