# Incoming document `syn-42d737c8e450ac0d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A Pod stuck in Pending cannot be scheduled onto a node.
- Value in the knowledge base: `Pending`
- New information it adds: Explains how to read FailedScheduling event counts, effective requests (init containers, LimitRange, overhead), allocatable capacity, priority and preemption, and a custom schedulerName as further causes of a Pod waiting for a node.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/debug-application-cluster/synthetic-42d737c8e450ac0d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "diagnosing the problem > debugging pods > my pod stays pending", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-application.md#diagnosing-the-problem/debugging-pods/my-pod-stays-pending#p1`) in `existing_knowledge_base/tasks/debug-application-cluster/debug-application.md`
   - section "debugging pods > my pod stays pending", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-pod-replication-controller.md#debugging-pods/my-pod-stays-pending#p1`) in `existing_knowledge_base/tasks/debug-application-cluster/debug-pod-replication-controller.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

