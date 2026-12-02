# Incoming document `syn-8ed647e62e6c4b2d-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Resource metrics are exposed through the metrics.k8s.io API.
- Value in the knowledge base: `metrics.k8s.io`
- Value in this document: `node-metrics.k8s.io`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/tasks/run-application/synthetic-8ed647e62e6c4b2d-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (5)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/tasks/configure-pod-container/assign-cpu-resource.md`
     - section "before you begin", block p6  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#before-you-begin#p6`)
   - `datasets/k8s-t0/docs/tasks/configure-pod-container/assign-memory-resource.md`
     - section "before you begin", block p6  (`content/en/docs/tasks/configure-pod-container/assign-memory-resource.md#before-you-begin#p6`)
   - `datasets/k8s-t0/docs/tasks/debug-application-cluster/resource-usage-monitoring.md`
     - section "resource metrics pipeline", block p1  (`content/en/docs/tasks/debug-application-cluster/resource-usage-monitoring.md#resource-metrics-pipeline#p1`)
   - `datasets/k8s-t0/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md`
     - section "autoscaling on multiple metrics and custom metrics", block p6  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough.md#autoscaling-on-multiple-metrics-and-custom-metrics#p6`)
   - `datasets/k8s-t0/docs/tasks/run-application/horizontal-pod-autoscale.md`
     - section "how does the horizontal pod autoscaler work", block p5  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#how-does-the-horizontal-pod-autoscaler-work#p5`)
     - section "support for metrics apis", block l2  (`content/en/docs/tasks/run-application/horizontal-pod-autoscale.md#support-for-metrics-apis#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

