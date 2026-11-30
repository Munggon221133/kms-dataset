# Incoming document `syn-3a0009aabde19d5d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Binding a Pod to a hostPort limits the number of places the Pod can be scheduled.
- Value in the knowledge base: `limits the number of places the Pod can be scheduled`
- New information it adds: Shows how to diagnose host port conflicts: scheduler event messages, listing Pods with host ports, node processes invisible to the scheduler, hostNetwork Pods, and alternatives.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/debug-application-cluster/synthetic-3a0009aabde19d5d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "services", block l1  (`content/en/docs/concepts/configuration/overview.md#services#l1`) in `existing_knowledge_base/concepts/configuration/overview.md`
   - section "diagnosing the problem > debugging pods > my pod stays pending", block l2  (`content/en/docs/tasks/debug-application-cluster/debug-application.md#diagnosing-the-problem/debugging-pods/my-pod-stays-pending#l2`) in `existing_knowledge_base/tasks/debug-application-cluster/debug-application.md`
   - section "debugging pods > my pod stays pending > using hostport", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-pod-replication-controller.md#debugging-pods/my-pod-stays-pending/using-hostport#p1`) in `existing_knowledge_base/tasks/debug-application-cluster/debug-pod-replication-controller.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

