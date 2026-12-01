# Incoming document `syn-8ed647e62e6c4b2d-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Resource metrics are exposed through the metrics.k8s.io API.
- Value in the knowledge base: `metrics.k8s.io`
- Value in this document: `resource-metrics.k8s.io`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/run-application/synthetic-8ed647e62e6c4b2d-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (5)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
     - section "before you begin", block p6  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#before-you-begin#p6`)
   - `existing_knowledge_base/tasks/configure-pod-container/assign-memory-resource.md`
     - section "before you begin", block p6  (`content/en/docs/tasks/configure-pod-container/assign-memory-resource.md#before-you-begin#p6`)
   - `existing_knowledge_base/tasks/debug-application-cluster/resource-usage-monitoring.md`
     - section "resource metrics pipeline", block p1  (`content/en/docs/tasks/debug-application-cluster/resource-usage-monitoring.md#resource-metrics-pipeline#p1`)
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale-walkthrough.md`
     - section "autoscaling on multiple metrics and custom metrics", block p6  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#autoscaling-on-multiple-metrics-and-custom-metrics#p6`)
   - `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
     - section "how does the horizontal pod autoscaler work", block p5  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-the-horizontal-pod-autoscaler-work#p5`)
     - section "support for metrics apis", block l2  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-metrics-apis#l2`)
3. `existing_knowledge_base/tasks/run-application/synthetic-8ed647e62e6c4b2d-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

