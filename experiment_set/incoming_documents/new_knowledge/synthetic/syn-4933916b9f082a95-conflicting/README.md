# Incoming document `syn-4933916b9f082a95-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A Pod stuck in the Waiting state has been scheduled to a worker node but can't run on that machine.
- Value in the knowledge base: `Waiting`
- Value in this document: `ContainerCreating`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/debug-application-cluster/synthetic-4933916b9f082a95-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-application.md`
     - section "diagnosing the problem > debugging pods > my pod stays waiting", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-application.md#diagnosing-the-problem/debugging-pods/my-pod-stays-waiting#p1`)
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-pod-replication-controller.md`
     - section "debugging pods > my pod stays waiting", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-pod-replication-controller.md#debugging-pods/my-pod-stays-waiting#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

