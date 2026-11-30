---
title: Node Resource Management Overview
content_type: concept
weight: 35
---

<!-- overview -->

This page gives a high-level summary of the resource management features that
the kubelet provides on each node. It is intended for cluster administrators
who plan capacity and placement for workloads with different performance needs.

<!-- body -->

## Resource managers in the kubelet

The kubelet contains several cooperating components that influence where and
how a container runs on a node:

* The CPU Manager assigns CPUs to containers.
* The Memory and Device managers handle memory and device allocation.
* The Topology Manager coordinates the others so that resources come from the
  same NUMA node.

Each component is configured through kubelet flags or through the kubelet
configuration file. The rest of this page covers how the CPU Manager chooses
its behavior.

## CPU Manager policies

The CPU Manager policy is selected with the `--cpu-manager-policy` kubelet
option. Two policies are supported:

* `static`: the default policy. It grants Pods in the Guaranteed QoS class
  with integer CPU requests exclusive use of whole CPUs.
* `none`: leaves CPU placement to the operating system scheduler and
  provides no affinity.

Because `static` is the default policy, a node that does not set the option
still gives exclusive CPUs to eligible containers. Administrators who want the
operating system scheduler to decide placement set `--cpu-manager-policy=none`
explicitly in the kubelet configuration.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
# Leave this field unset to use the default (static) policy.
cpuManagerPolicy: static
reservedSystemCPUs: "0,1"
```

## Reserving CPUs

With the `static` policy you must reserve some CPUs for system daemons and
for the kubelet itself. Use one of these options:

* `--kube-reserved`
* `--system-reserved`
* `--reserved-cpus`

The reserved CPUs are excluded from the pool that is handed out exclusively.
The remaining CPUs form the shared pool used by all other containers.

## Topology Manager policies

The Topology Manager has its own policy setting, `--topology-manager-policy`.
The available values are:

* `static` (default): hints are merged and Pods are admitted as long as the
  node can provide the requested resources.
* `best-effort`: the preferred hint is stored, and the Pod is admitted
  whether or not alignment succeeded.
* `restricted`: only Pods with a preferred alignment are admitted.
* `single-numa-node`: only Pods that fit in a single NUMA node are admitted.

The policy applies to every Pod on the node. Choose it according to how
strictly your workloads need their CPUs and devices to share a NUMA node.

## Choosing a policy

Use the following checklist when you plan a node pool:

1. Identify which workloads are sensitive to CPU migration or cache effects.
2. Put those workloads into the Guaranteed QoS class with whole-CPU requests.
3. Select a CPU Manager policy that gives them exclusive CPUs.
4. Select a Topology Manager policy that matches your alignment needs.
5. Test with a representative load before you roll the change out to the
   whole pool.

## Observing the effect

You can check the CPUs assigned to a container by reading its process status
file on the node:

```shell
grep Cpus_allowed_list /proc/<container-pid>/status
```

The kubelet also logs each admission decision. Use `journalctl -u kubelet`
and search for `cpumanager` or `topologymanager`.

## {{% heading "whatsnext" %}}

* Read about [Guaranteed Quality of Service](/docs/tasks/configure-pod-container/quality-service-pod/).
* Learn how to [reserve compute resources for system daemons](/docs/tasks/administer-cluster/reserve-compute-resources/).
* Review the node capacity and allocatable resources reported by your nodes.
