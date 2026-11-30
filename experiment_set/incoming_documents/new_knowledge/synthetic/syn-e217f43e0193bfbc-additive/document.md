---
title: Check Allocatable Resources Before Running Task Examples
content_type: task
weight: 15
---

<!-- overview -->

Many of the resource-management tasks in this documentation create Pods that request
CPU or memory. Whether those Pods start depends on what your Nodes can still offer,
which is often less than the machine size suggests. This page shows how to measure
the capacity that is available to your workloads, so that you can tell a real
shortage from a configuration mistake.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

Your cluster must have at least 1 CPU available for use to run the task examples.

<!-- steps -->

## Capacity and allocatable

Each Node reports two related numbers in its status. `capacity` is the total amount
of a resource on the machine. `allocatable` is the amount that Pods may use, after the
kubelet reserves some for the operating system, for Kubernetes system daemons, and
for eviction thresholds.

Print both for every Node:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,CPU_CAP:.status.capacity.cpu,CPU_ALLOC:.status.allocatable.cpu
```

The output looks similar to this:

```
NAME     CPU_CAP   CPU_ALLOC
node-1   2         1930m
node-2   4         3920m
```

The suffix `m` stands for millicpu, where 1000m equals one CPU.

## See what is already requested

Allocatable is the ceiling. The scheduler also subtracts the requests of Pods that
already run on the Node. Describe a Node to see the totals:

```shell
kubectl describe node node-1
```

Look at the section named `Allocated resources`:

```
Allocated resources:
  Resource           Requests      Limits
  --------           --------      ------
  cpu                950m (49%)    300m (15%)
  memory             240Mi (6%)    340Mi (9%)
```

The difference between the allocatable CPU and the CPU requests is what a new Pod can
still ask for on that Node.

## Add up the free CPU across the cluster

A single Pod must fit on one Node, so the free CPU on each Node matters more than the
total. A small script helps you compare them:

```shell
for n in $(kubectl get nodes -o name); do
  echo "== $n"
  kubectl describe $n | grep -A3 "Allocated resources" | tail -n 2
done
```

If the free CPU is spread thinly over many Nodes, a Pod with a large request may stay
`Pending` even though the cluster total looks sufficient.

## Recognize an insufficient CPU error

When no Node fits, the scheduler records an event on the Pod. Describe the Pod to read
it:

```shell
kubectl describe pod my-pod
```

A message of the following form identifies the problem:

```
0/3 nodes are available: 3 Insufficient cpu.
```

This event tells you that every Node was ruled out because of its CPU, not because of
taints, affinity or any other rule.

## Reduce the pressure

If the cluster is short on CPU, you have these options:

- Lower the CPU request in the example manifest.
- Delete Pods from earlier exercises that you no longer need.
- Add a Node, or use a Node pool with larger machines.

Do not remove system Pods in the `kube-system` namespace to make room, because the
cluster depends on them.

## Clean up

Delete any Pods you created while trying the commands on this page:

```shell
kubectl delete pod my-pod
```

## {{% heading "whatsnext" %}}

* Read about [resource units in Kubernetes](/docs/concepts/configuration/manage-resources-containers/).
* Read about [reserving compute resources for system daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).
