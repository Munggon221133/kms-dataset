# Incoming document `syn-5fb105585b718383-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Passing --cascade=false to kubectl delete leaves the managed Pods behind.
- Value in the knowledge base: `--cascade=false`
- New information it adds: How to find, inspect (owner references, retained PVCs) and re-adopt or clean up the Pods left behind after a StatefulSet is deleted with --cascade=false.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/run-application/synthetic-5fb105585b718383-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "updating a daemonset", block p3  (`content/en/docs/concepts/workloads/controllers/daemonset.md#updating-a-daemonset#p3`) in `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
   - section "working with replicasets > deleting just a replicaset", block p1  (`content/en/docs/concepts/workloads/controllers/replicaset.md#working-with-replicasets/deleting-just-a-replicaset#p1`) in `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
   - section "working with replicationcontrollers > deleting just a replicationcontroller", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#working-with-replicationcontrollers/deleting-just-a-replicationcontroller#p2`) in `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
   - section "deleting a statefulset", block p6  (`content/en/docs/tasks/run-application/delete-stateful-set.md#deleting-a-statefulset#p6`) in `existing_knowledge_base/tasks/run-application/delete-stateful-set.md`
   - section "deleting a statefulset", block p8  (`content/en/docs/tasks/run-application/delete-stateful-set.md#deleting-a-statefulset#p8`) in `existing_knowledge_base/tasks/run-application/delete-stateful-set.md`
   - section "deleting statefulsets > cascading delete", block p3  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#deleting-statefulsets/cascading-delete#p3`) in `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
   - section "deleting statefulsets > non cascading delete", block p3  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#deleting-statefulsets/non-cascading-delete#p3`) in `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

