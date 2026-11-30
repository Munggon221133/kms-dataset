# Incoming document `syn-3a0009aabde19d5d-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Binding a Pod to a hostPort limits the number of places the Pod can be scheduled.
- Value in the knowledge base: `limits the number of places the Pod can be scheduled`
- Value in this document: `restricts the Pod to at most one replica per zone`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/debug-application-cluster/synthetic-3a0009aabde19d5d-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/overview.md`
     - section "services", block l1  (`content/en/docs/concepts/configuration/overview.md#services#l1`)
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-application.md`
     - section "diagnosing the problem > debugging pods > my pod stays pending", block l2  (`content/en/docs/tasks/debug-application-cluster/debug-application.md#diagnosing-the-problem/debugging-pods/my-pod-stays-pending#l2`)
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-pod-replication-controller.md`
     - section "debugging pods > my pod stays pending > using hostport", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-pod-replication-controller.md#debugging-pods/my-pod-stays-pending/using-hostport#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

