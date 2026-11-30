---
title: Estimating Node Capacity for Resource Management Tasks
content_type: concept
weight: 65
---

<!-- overview -->

The resource management tasks in this section create namespaces, quotas, LimitRanges and
test Pods. Before you start, it helps to know how much of a node's memory is actually
available to Pods. This page shows how to read that capacity and how to plan test workloads.

Each node in your cluster must have at least 1 GiB of memory for the resource management
tasks. The sections below explain what part of that memory Pods can use.

<!-- body -->

## Capacity and allocatable memory

Every node reports two memory figures:

* **Capacity** is the total memory of the machine.
* **Allocatable** is the memory that Pods can request. It is the capacity minus the
  reservations for the operating system, for Kubernetes system daemons, and for the
  eviction threshold.

Print both for a node:

```shell
kubectl get node <node-name> -o jsonpath='{.status.capacity.memory}{"\n"}{.status.allocatable.memory}{"\n"}'
```

The allocatable value is always smaller than the capacity. A node with exactly 1 GiB of
capacity therefore has less than 1 GiB for Pods, which matters when a task asks for a
request close to that figure.

## Where the reservations come from

The kubelet subtracts three amounts:

| Setting | Purpose |
|---------|---------|
| `kubeReserved` | Memory held back for Kubernetes system daemons such as the kubelet and the container runtime |
| `systemReserved` | Memory held back for operating system services |
| `evictionHard` | Memory threshold below which the kubelet starts evicting Pods |

You can set them in the kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
kubeReserved:
  memory: 200Mi
systemReserved:
  memory: 100Mi
evictionHard:
  memory.available: 100Mi
```

## See how much is already requested

To find out how much memory is left on a node, describe it and read the
`Allocated resources` section:

```shell
kubectl describe node <node-name>
```

The output is similar to this:

```
Allocated resources:
  Resource           Requests     Limits
  --------           --------     ------
  cpu                750m (37%)   0 (0%)
  memory             350Mi (9%)   500Mi (13%)
```

Add the memory request of the test Pod you plan to create to the figure in the
`Requests` column. If the sum exceeds the allocatable memory, the Pod stays `Pending`.

## Diagnose a Pending test Pod

When a Pod from a quota or LimitRange task does not start, check its events:

```shell
kubectl describe pod <pod-name> --namespace=<namespace>
```

A message such as `Insufficient memory` means that no node has enough allocatable memory
left for the request. Remove other workloads from the node, lower the request in your
manifest, or add a node with more memory.

## Plan test values

Choose values for quotas and LimitRanges that fit inside the smallest node in the cluster.
A practical approach:

1. Find the smallest allocatable memory among your nodes.
2. Keep the sum of all test requests below half of that figure.
3. Keep the largest single limit well below the allocatable memory of one node.

For example, if the smallest node has 700Mi allocatable, use requests of 100Mi to 200Mi
and a namespace quota of at most 350Mi.

## Using a local cluster

A single-node local cluster often runs with the smallest memory budget. Give the virtual machine
or container that hosts it enough memory for the system Pods plus your test Pods,
and check the allocatable figure after the cluster starts.

## Clean up

Remove the namespaces that you created for testing so that their quotas and Pods stop
using memory:

```shell
kubectl delete namespace <namespace>
```

## {{% heading "whatsnext" %}}

* Read [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).
* Read [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/).
* Read [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/).
