# Incoming document `syn-4933916b9f082a95-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A Pod stuck in the Waiting state has been scheduled to a worker node but can't run on that machine.
- Value in the knowledge base: `Waiting`
- Value in this document: `ContainerCreating`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/debug-application-cluster/synthetic-4933916b9f082a95-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-application.md`
     - section "diagnosing the problem > debugging pods > my pod stays waiting", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-application.md#diagnosing-the-problem/debugging-pods/my-pod-stays-waiting#p1`)
   - `existing_knowledge_base/tasks/debug-application-cluster/debug-pod-replication-controller.md`
     - section "debugging pods > my pod stays waiting", block p1  (`content/en/docs/tasks/debug-application-cluster/debug-pod-replication-controller.md#debugging-pods/my-pod-stays-waiting#p1`)
3. `existing_knowledge_base/tasks/debug-application-cluster/synthetic-4933916b9f082a95-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

