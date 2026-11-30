---
title: Auditing Priority and Protecting Cluster Add-ons
content_type: task
weight: 70
---

<!-- overview -->

This page shows how cluster administrators can inspect the priority settings of a
cluster, check which Pods run with elevated priority, and limit who is allowed to
use the highest priorities. It builds on
[Guaranteed Scheduling For Critical Add-On Pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/).

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read cluster-scoped resources, and for the later steps,
permission to create ResourceQuota objects.

<!-- steps -->

## Inspect the priority classes in your cluster

PriorityClass is a cluster-scoped resource in the `scheduling.k8s.io` API group.
List all of them with:

```shell
kubectl get priorityclasses
```

The output shows the name, the integer value, and whether the class is the global
default. Every cluster contains the two built-in classes `system-cluster-critical` and
`system-node-critical`, next to any classes that you or your platform team created.

To see the full definition of a class, including its description and its
`preemptionPolicy`:

```shell
kubectl get priorityclass system-node-critical -o yaml
```

The built-in classes have very large values, higher than any value that you may
assign to your own classes. Values above one billion are reserved for system use,
and the API server rejects a user-defined PriorityClass that tries to use one.

## Find Pods that run with elevated priority

Each Pod records the resolved integer value in `spec.priority`, in addition to the
name of the class in `spec.priorityClassName`. You can list both for every Pod in
the cluster:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NAMESPACE:.metadata.namespace,NAME:.metadata.name,CLASS:.spec.priorityClassName,PRIORITY:.spec.priority
```

Review the result regularly. Pods that use a high priority can evict others when
the cluster is short of resources, so every such Pod should have a clear reason to
exist. Typical legitimate users are DNS, the network plugin, and the node agents.

## Understand the effect on scheduling

A Pod with a high priority is placed ahead of lower-priority Pods in the scheduling
queue. If no node has enough free resources, the scheduler may preempt lower-priority
Pods to make room. Keep these points in mind:

- Preemption respects the termination grace period of the victim Pods, so the space
  does not become available instantly.
- Preemption tries to honor PodDisruptionBudgets on a best-effort basis, but does
  not guarantee it.
- A Pod with `preemptionPolicy: Never` waits in the queue ahead of others but never
  evicts running Pods.

## Restrict the use of high priorities

By default, any user who can create a Pod can set `priorityClassName` to any class
that exists. To keep application teams from claiming the highest priorities, use a
ResourceQuota with a `scopeSelector` on the priority class:

```yaml
apiVersion: v1
kind: ResourceQuota
metadata:
  name: block-critical
  namespace: team-apps
spec:
  hard:
    pods: "0"
  scopeSelector:
    matchExpressions:
    - operator: In
      scopeName: PriorityClass
      values:
      - system-node-critical
      - system-cluster-critical
```

With this quota in a namespace, no Pod in that namespace can use either class, because
the quota allows zero such Pods. Create one quota like this in every namespace that
belongs to an ordinary application team.

Check that the quota works by trying to create a Pod that sets the class:

```shell
kubectl run probe --image=busybox:1.28 --restart=Never \
  --overrides='{"spec":{"priorityClassName":"system-node-critical"}}' \
  --namespace team-apps -- sleep 3600
```

The request is rejected with a message that the quota is exceeded.

## Monitor for unexpected preemption

Preemption leaves traces that you can look for. Events on the victim Pod record that
it was preempted, and the scheduler exposes metrics about preemption attempts and
victims. If you notice repeated preemption of an important workload, review which
Pods hold high priorities and whether the workload needs a higher class of its own.

```shell
kubectl get events --all-namespaces --field-selector reason=Preempted
```

## {{% heading "whatsnext" %}}

* Read about [Pod priority and preemption](/docs/concepts/configuration/pod-priority-preemption/).
* Learn about [resource quotas](/docs/concepts/policy/resource-quotas/).
* Read about [Pod disruptions](/docs/concepts/workloads/pods/disruptions/).
