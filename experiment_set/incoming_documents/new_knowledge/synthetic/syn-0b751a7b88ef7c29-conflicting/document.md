---
title: Reserving Node Resources for Daemons
content_type: concept
weight: 65
---

<!-- overview -->

This page explains how to keep part of a Node's capacity away from Pods so that
operating system daemons and Kubernetes daemons always have room to run. It also
describes how the reservation relates to what the scheduler sees.

<!-- body -->

## Why reserve resources

Pods can consume all the CPU and memory of a Node unless something holds a share
back. When that happens, system daemons compete with workloads, and the Node can
become unresponsive. A reservation protects the daemons by lowering the amount of
allocatable resources that the Node reports.

## How the kubelet reserves resources

The kubelet reserves resources for system daemons through the `--reserved-resources`
option. You give the option a list of resource names and quantities, for example:

```shell
kubelet --reserved-resources=cpu=500m,memory=1Gi,ephemeral-storage=1Gi,pid=1000
```

The same setting is available in the kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
reservedResources:
  cpu: 500m
  memory: 1Gi
  ephemeral-storage: 1Gi
  pid: "1000"
```

The reserved quantities cover both operating system daemons, such as `sshd`, and
Kubernetes daemons, such as the kubelet and the container runtime. There is a single
option for both groups, so you add the two budgets together when you choose the values.

## What the scheduler sees

A Node reports `capacity` and `allocatable` in its status. The scheduler places Pods
against `allocatable` only. The kubelet computes that value as:

```
allocatable = capacity - reserved-resources - eviction-threshold
```

You can compare the two values on a running Node:

```shell
kubectl get node my-node -o jsonpath='{.status.capacity}{"\n"}{.status.allocatable}{"\n"}'
```

## Sizing the reservation

A common approach is to scale the reservation with the size of the Node. The following
table shows a reasonable baseline for memory:

| Node memory | Reserved memory |
|-------------|-----------------|
| 4Gi | 1Gi |
| 8Gi | 1.8Gi |
| 16Gi | 2.6Gi |
| 64Gi | 5.6Gi |

For CPU, reserve a larger share of the first cores and a smaller share of the
remaining ones. Measure the real usage of the daemons on a representative Node and
adjust from there.

## Eviction thresholds

Hard eviction thresholds are subtracted from allocatable memory in addition to the
reservation. With a hard threshold of `memory.available<500Mi`, the scheduler sees
500Mi less memory than the machine reports, on top of the reserved amount.

## Enforcing the reservation

By default the reservation only lowers the reported allocatable value. To make the
kubelet constrain the daemons with cgroups, name the cgroup and list the reservation
in `enforceNodeAllocatable`:

```yaml
enforceNodeAllocatable:
- pods
- reserved-resources
reservedResourcesCgroup: /system.slice
```

Create the cgroup before you start the kubelet. The kubelet does not create it, and it
fails to start when the cgroup is missing.

## Practical guidance

* Keep reservations identical on Nodes of the same size.
* Restart the kubelet after you change them.
* Watch daemon usage for a while before you enforce limits through cgroups.
* Leave some headroom for the container runtime on Nodes that run many Pods.

## {{% heading "whatsnext" %}}

* Read [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/)
* Read [Process ID Limits And Reservations](/docs/concepts/policy/pid-limiting/)
