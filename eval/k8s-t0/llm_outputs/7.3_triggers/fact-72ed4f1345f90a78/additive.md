---
title: Sizing machines for a kubeadm cluster
content_type: concept
weight: 25
---

<!-- overview -->
This page gives guidance on choosing machine sizes when you build a cluster with kubeadm. It builds on the
requirements listed in [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/)
and [Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

<!-- body -->
## Minimums are a floor, not a target

The installation guide lists 2 CPUs and 2 GB of RAM as the minimum for a machine. These figures let kubeadm
complete its preflight checks and start the control-plane components. They do not leave much headroom for
workloads, add-ons or growth in the number of objects stored in etcd.

Treat the minimums as the smallest machine on which a test cluster can run, and size production machines from the
expected load.

## How the preflight check works

During `kubeadm init` and `kubeadm join`, kubeadm runs a preflight check called `NumCPU`. The check
reads the number of logical processors that the operating system reports, and it fails when the count is below
the minimum for that kind of node.

The check counts logical processors. On a virtual machine, that is the number of vCPUs that the hypervisor
exposes, not the number of physical cores behind them. Containers started with a CPU limit may report the host's
processor count, so run the check on the machine itself rather than from inside a restricted environment.

You can list all preflight checks and their outcome without changing the machine:

```shell
kubeadm init phase preflight
```

## Skipping the check in a lab

For a throwaway lab environment you can tell kubeadm to ignore the `NumCPU` check:

```shell
kubeadm init --ignore-preflight-errors=NumCPU
```

This turns the error into a warning. It does not add processing capacity. A control plane that runs on too few
processors shows symptoms such as slow API responses, missed leader election renewals and etcd warnings about
slow disk or network calls. Do not use the flag on a cluster that serves real traffic.

## Where the CPU goes

On a control-plane node, the main consumers are:

* `kube-apiserver`, whose load grows with the number of clients, watches and requests per second.
* `etcd`, which is sensitive to latency more than to raw throughput. A busy neighbor on the same machine can
  delay its disk writes and cause leader changes.
* `kube-controller-manager` and `kube-scheduler`, whose usage grows with the number of Pods and nodes.

On a worker node, the kubelet and the container runtime use a modest, steady amount of CPU. The rest is available to
Pods, so size worker nodes from the sum of the CPU requests of the Pods you plan to schedule, plus a reserve for
system daemons.

## Reserving resources for system daemons

The kubelet can set aside CPU for the operating system and for Kubernetes daemons so that Pods cannot starve
them. In a kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
kubeReserved:
  cpu: 200m
systemReserved:
  cpu: 200m
```

The reserved amount is subtracted from the node's allocatable CPU, which you can inspect with
`kubectl describe node <node-name>`.

## Monitoring after the cluster is running

Once the cluster serves workloads, watch the CPU use of the control-plane components. A sustained high value on
the API server is a signal to add processors, to add control-plane nodes behind a load balancer, or to reduce the
request rate of noisy clients. Check the values again whenever you add many nodes or controllers.

## {{% heading "whatsnext" %}}

* [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/)
* [Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/)
* [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/)
