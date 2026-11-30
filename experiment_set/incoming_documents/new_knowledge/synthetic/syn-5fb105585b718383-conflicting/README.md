# Incoming document `syn-5fb105585b718383-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Passing --cascade=false to kubectl delete leaves the managed Pods behind.
- Value in the knowledge base: `--cascade=false`
- Value in this document: `--cascade=detach`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/run-application/synthetic-5fb105585b718383-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (5)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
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
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

