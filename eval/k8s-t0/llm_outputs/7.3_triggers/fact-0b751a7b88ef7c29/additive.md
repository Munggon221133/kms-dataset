---
title: Resource Reservations and Eviction Thresholds on Nodes
content_type: concept
weight: 60
---

<!-- overview -->

This page describes how the kubelet combines resource reservations with eviction
thresholds to decide how much of a Node's capacity is available to Pods, and gives
a worked example you can adapt for your own Nodes.

<!-- body -->

## Node capacity and allocatable resources

Every Node reports two sets of numbers in its status:

* `capacity`: the total resources of the machine.
* `allocatable`: the part of that capacity that the scheduler may hand out to Pods.

The kubelet computes allocatable resources like this:

```
allocatable = capacity - system-reserved - kube-reserved - eviction-threshold
```

The `--system-reserved` option sets aside resources for operating system daemons
such as `sshd` and `udev`. The `--kube-reserved` option sets aside resources for
Kubernetes system daemons such as the kubelet and the container runtime. The
eviction threshold is the amount of memory the kubelet keeps free so that it can
act before the Node runs out.

## Eviction thresholds count against allocatable memory

Hard eviction thresholds are subtracted from allocatable memory, even though they
are not a reservation in the strict sense. If you set a hard threshold such as
`memory.available<500Mi`, the scheduler sees 500Mi less memory on the Node than
the machine reports. Soft thresholds are not subtracted, because the kubelet only
acts on them after a grace period.

This is useful to know when you compare `capacity` and `allocatable` on a Node
and find that the difference is larger than your reservations alone.

## Worked example

Consider a Node with these properties:

| Resource | Capacity |
|----------|----------|
| CPU | 8 cores |
| Memory | 32Gi |
| Ephemeral storage | 100Gi |

The kubelet is started with these settings in its configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
systemReserved:
  cpu: 500m
  memory: 1Gi
kubeReserved:
  cpu: 500m
  memory: 2Gi
evictionHard:
  memory.available: "500Mi"
```

The allocatable memory is then 32Gi - 1Gi - 2Gi - 500Mi, which is about 28.5Gi. The
allocatable CPU is 8 - 0.5 - 0.5, which is 7 cores. You can check the result:

```shell
kubectl get node my-node -o jsonpath='{.status.allocatable}'
```

## Enforcing the reservations

By default, the kubelet only subtracts reservations when it reports allocatable
resources. It does not stop system daemons from using more than they reserved.
To enforce a reservation with cgroups, add the matching entries to the
`enforceNodeAllocatable` list:

```yaml
enforceNodeAllocatable:
- pods
- system-reserved
- kube-reserved
```

If you enforce `system-reserved` or `kube-reserved`, the kubelet also needs the
names of the cgroups to constrain, set with `systemReservedCgroup` and
`kubeReservedCgroup`. The kubelet does not create these cgroups. Create them before
you start the kubelet, otherwise it fails to start.

## Reserving process IDs

Reservations apply to more than CPU and memory. You can reserve process IDs by
adding a `pid` key to the reservation values, for example `pid=1000`. This keeps
a number of process IDs free for system daemons so that a runaway workload cannot
exhaust them. See [Process ID Limits And Reservations](/docs/concepts/policy/pid-limiting/)
for the details.

## Practical guidance

* Start with small reservations and watch the actual usage of system daemons on a
  representative Node before you raise them.
* Keep reservations the same on Nodes of the same size, so that the scheduler sees
  predictable allocatable values.
* Remember that a change to reservations takes effect only after the kubelet restarts.
* Avoid enforcing reservations on cgroups until you have measured the daemons, as an
  undersized cgroup can cause the daemon inside it to be killed.

## {{% heading "whatsnext" %}}

* Read [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/)
* Read [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/)
* Read [Process ID Limits And Reservations](/docs/concepts/policy/pid-limiting/)
