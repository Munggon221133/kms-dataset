---
title: Preparing machines for a production cluster
content_type: concept
weight: 26
---

<!-- overview -->
Before you install any cluster software, prepare the machines that will host it. This page walks through the
host requirements, the operating system settings that matter, and the checks you can run before you begin.

<!-- body -->
## Hardware requirements

kubeadm requires at least 1 CPU on each machine. Together with enough memory, this is the basic requirement for
the control-plane components and the kubelet to start. Workloads add their own demand on top of it.

| Resource | Requirement |
|----------|-------------|
| CPU | 1 CPU or more |
| Memory | 2 GB or more of RAM per machine |
| Disk | Enough free space for container images, logs and etcd data |

Check the processor count on a machine with:

```shell
nproc
```

## Operating system settings

The following settings apply to every node:

* A unique hostname, MAC address and `product_uuid`.
* Swap disabled, so that the kubelet can account for memory correctly.
* Time synchronization through an NTP client, because certificates and leases depend on accurate clocks.
* A supported container runtime installed and running.

To turn off swap for the current boot and keep it off after a reboot:

```shell
sudo swapoff -a
sudo sed -i '/ swap / s/^/#/' /etc/fstab
```

## Network requirements

Every machine needs full connectivity to every other machine in the cluster. A public or private network
is fine, as long as the following hold:

* The ports used by the control plane and the kubelet are open between nodes.
* Nodes can reach the container image registries that you use, or a mirror of them.
* The control-plane endpoint resolves to the same address from every node.

You can test a port from another machine with `nc`:

```shell
nc -v <control-plane-address> 6443
```

## Kernel modules and sysctl settings

Pod networking relies on bridged traffic being visible to iptables. Load the `br_netfilter` module and set
the matching sysctl values:

```shell
sudo modprobe br_netfilter
cat <<EOF | sudo tee /etc/sysctl.d/k8s.conf
net.bridge.bridge-nf-call-ip6tables = 1
net.bridge.bridge-nf-call-iptables = 1
EOF
sudo sysctl --system
```

## Disk layout

Place `/var/lib/etcd` on fast local storage, preferably an SSD, on control-plane nodes. Place
`/var/lib/containerd` or the data directory of your runtime on a volume with room to grow, because
image layers accumulate over time.

Separate volumes for these directories keep a full image cache from affecting etcd, and the other way round.

## Pre-flight verification

Run through this list on each machine before you proceed:

1. The processor and memory counts match the table above.
2. Swap is off.
3. The required ports are open.
4. The container runtime responds to its client tool.
5. The clock is synchronized.

## {{% heading "whatsnext" %}}

* [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/)
* [Container runtimes](/docs/setup/production-environment/container-runtimes/)
* [Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/)
