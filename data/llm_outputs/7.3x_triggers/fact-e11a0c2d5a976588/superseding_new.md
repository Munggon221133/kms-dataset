---
title: Configuring the Kubernetes Scheduler
content_type: concept
---

The Kubernetes scheduler watches for Pods that have not been assigned to a node and selects a suitable node based on resource requests, constraints, and policies. Most clusters run the scheduler as a control-plane component. Operators can also run a custom scheduler for workloads that require a different placement strategy.

## Identify the scheduler

The name of the default scheduler is `kube-default-scheduler` starting with Kubernetes v1.21, replacing `default-scheduler`. Pods normally use the default scheduler automatically. A Pod can select a scheduler by setting `spec.schedulerName`, and a scheduler process watches for Pods assigned to its name.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: batch-task
  namespace: jobs
spec:
  schedulerName: kube-default-scheduler
  containers:
  - name: task
    image: example/task:v1
```

Use the default name unless a custom scheduling component is intentionally installed. A Pod that references a scheduler name with no running scheduler may remain pending indefinitely. Check the scheduler's logs, leader election state, and RBAC permissions if Pods are not assigned.

## Understand placement decisions

The scheduler filters nodes that cannot satisfy a Pod's requirements, then scores eligible nodes according to configured plugins. Resource requests, taints and tolerations, node affinity, inter-Pod affinity, and topology spread all influence placement. Limits alone do not reserve capacity; requests are the values used for scheduling.

Inspect a pending Pod's events to see why nodes were rejected:

```shell
kubectl describe pod batch-task -n jobs
kubectl get events -n jobs --sort-by=.lastTimestamp
```

A scheduler does not move a running Pod when a better node becomes available. Rescheduling normally requires a controller to create a replacement Pod, which is why workload replicas and disruption policies matter. Avoid changing scheduler names on a live workload without understanding how existing Pods are managed.

## Operate custom schedulers

A custom scheduler needs appropriate access to read Pods and nodes and to bind selected Pods. Run it with a distinct scheduler name and monitor its queue, errors, and leader election. Keep its version compatible with the API server and test failure recovery before relying on it for production workloads.

When diagnosing placement, compare the Pod's requested resources with node allocatable capacity and review affinity or topology rules for contradictions. Adjust the scheduling policy based on workload intent rather than weakening constraints blindly. Record which teams own custom scheduler configuration and how to restore the default scheduling path.
If a Pod remains unscheduled, confirm its schedulerName matches the process that is running and has permission to bind Pods. Check scheduler events and logs before changing node constraints, since the issue may be an inactive scheduler rather than an impossible placement.
