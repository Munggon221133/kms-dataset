# Incoming document `syn-8ed647e62e6c4b2d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Resource metrics are exposed through the metrics.k8s.io API.
- Value in the knowledge base: `metrics.k8s.io`
- New information it adds: Shows how to check APIService availability, query the raw metrics endpoint with kubectl get --raw, and diagnose missing-metrics failures such as absent container requests and sampling delay.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/run-application/synthetic-8ed647e62e6c4b2d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "before you begin", block p6  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#before-you-begin#p6`) in `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
   - section "before you begin", block p6  (`content/en/docs/tasks/configure-pod-container/assign-memory-resource.md#before-you-begin#p6`) in `existing_knowledge_base/tasks/configure-pod-container/assign-memory-resource.md`
   - section "resource metrics pipeline", block p1  (`content/en/docs/tasks/debug-application-cluster/resource-usage-monitoring.md#resource-metrics-pipeline#p1`) in `existing_knowledge_base/tasks/debug-application-cluster/resource-usage-monitoring.md`
   - section "autoscaling on multiple metrics and custom metrics", block p6  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#autoscaling-on-multiple-metrics-and-custom-metrics#p6`) in `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale-walkthrough.md`
   - section "how does the horizontal pod autoscaler work", block p5  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-the-horizontal-pod-autoscaler-work#p5`) in `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
   - section "support for metrics apis", block l2  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-metrics-apis#l2`) in `existing_knowledge_base/tasks/run-application/horizontal-pod-autoscale.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

