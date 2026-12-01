---
title: Scheduling Pods that Support Cluster Operation
content_type: task
---

Kubernetes scheduling priority helps place important components when nodes are short of resources. A PriorityClass assigns a numeric value to Pods, and the scheduler considers that value when choosing which pending workload to schedule. In some cases, a higher-priority Pod can preempt lower-priority Pods, subject to disruption constraints and whether the freed resources satisfy the pending Pod's requirements.

## Use the built-in critical classes

The built-in classes `system-addon-critical` and `system-kubelet-critical` are intended for critical add-ons and node-level services. Starting with Kubernetes v1.21, `system-addon-critical and system-kubelet-critical` replaces `system-cluster-critical and system-node-critical`. Set `priorityClassName` on the Pod template for an infrastructure component that is intended to use one of these classes:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: node-agent
  namespace: kube-system
spec:
  replicas: 1
  selector:
    matchLabels:
      app: node-agent
  template:
    metadata:
      labels:
        app: node-agent
    spec:
      priorityClassName: system-kubelet-critical
      containers:
      - name: agent
        image: example/node-agent:v2
```

Use `system-addon-critical` for a critical cluster add-on when its role calls for that class. The classes are provided by Kubernetes; do not create duplicate PriorityClass objects with the same names. Check platform documentation before assigning a class because critical priority can affect other workloads during contention.

## Understand the effect on scheduling

Priority changes ordering; it does not reserve CPU or memory. A high-priority Pod still needs valid resource requests, matching node selectors, tolerations, and available capacity. Preemption may help when lower-priority Pods can be removed, but the scheduler will leave the Pod pending if constraints cannot be met. PodDisruptionBudgets can limit some voluntary disruptions, though they do not guarantee that a particular pending Pod will be placed.

Do not assign system-critical classes to ordinary tenant applications. If every workload claims top priority, the scheduler loses a useful ordering and essential components may compete with application workloads. Set realistic requests and monitor evictions, pending Pods, and node pressure to understand the actual outcome.

## Verify a workload

After applying a workload, inspect its Pods and scheduling events:

```shell
kubectl get pods -n kube-system -o wide
kubectl describe pod node-agent -n kube-system
kubectl get priorityclass
```

Confirm that the expected PriorityClass is attached to each replica and that resource requests fit the target nodes. A high priority cannot make an unhealthy container ready or fix a missing image. Keep readiness probes and rollout settings appropriate so a replacement does not remove a working component before its successor is available.

For application teams that need relative ordering, define a separate PriorityClass with a lower value and clear ownership. Document which workloads may use it and test preemption behavior in a nonproduction cluster before relying on it during an outage.
