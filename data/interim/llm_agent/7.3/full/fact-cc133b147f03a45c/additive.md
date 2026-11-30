---
title: Preparing Nodes for a Production Cluster
content_type: concept
weight: 25
---

<!-- overview -->

Before you run an installation tool such as kubeadm, kops or Kubespray, the machines
that will become nodes need some preparation. This page collects host-level checks that
apply to every installer and that help you avoid the most common failures during bootstrap.

Ubuntu 16.04 is a supported operating system for these tools, as are the other distributions
listed on each installer's page. The checks below are the same for all of them.

<!-- body -->

## Verify unique host identity

Each node must have a unique hostname, MAC address and `product_uuid`. Duplicates cause
confusing registration errors, particularly with cloned virtual machines.

```shell
hostname
ip link
sudo cat /sys/class/dmi/id/product_uuid
```

Compare the output across nodes before you continue. If a cloned machine shares a
`machine-id` with its source, regenerate it:

```shell
sudo rm /etc/machine-id
sudo systemd-machine-id-setup
```

## Disable swap

The kubelet does not run with swap enabled by default. Turn swap off immediately and
make the change permanent:

```shell
sudo swapoff -a
sudo sed -i '/ swap / s/^/#/' /etc/fstab
```

Check the result with `free -h`. The `Swap` line must show `0B`.

## Load required kernel modules

Pod networking relies on bridged traffic being visible to iptables. Load the modules and
set the matching sysctl values:

```shell
cat <<EOT | sudo tee /etc/modules-load.d/k8s.conf
overlay
br_netfilter
EOT

cat <<EOT | sudo tee /etc/sysctl.d/k8s.conf
net.bridge.bridge-nf-call-iptables  = 1
net.bridge.bridge-nf-call-ip6tables = 1
net.ipv4.ip_forward                 = 1
EOT

sudo sysctl --system
```

## Synchronize clocks

Certificates issued during installation are time-sensitive. Install a time synchronization
service on every node and confirm that clocks agree:

```shell
timedatectl status
```

The line `System clock synchronized: yes` must be present. Clock drift of more than a few
seconds between control plane nodes can break leader election.

## Open the required ports

Control plane nodes and worker nodes use different ports. The following table lists the
defaults that firewalls between nodes must allow.

| Node role | Port | Purpose |
|-----------|------|---------|
| Control plane | 6443 | Kubernetes API server |
| Control plane | 2379-2380 | etcd client and peer traffic |
| All nodes | 10250 | kubelet API |
| Control plane | 10257 | kube-controller-manager |
| Control plane | 10259 | kube-scheduler |
| Worker | 30000-32767 | NodePort Services |

Test a port from another node with `nc -zv <address> 6443` once the API server is running.

## Choose a container runtime

Install a container runtime that implements the Container Runtime Interface on every node
before you run the installer. Confirm that the runtime socket exists, for example
`/var/run/containerd/containerd.sock`, and that the runtime uses the `systemd` cgroup
driver when the host uses systemd. A mismatch between the kubelet and runtime cgroup
drivers is a frequent cause of kubelet crash loops.

## Plan for repeatable provisioning

When you build more than a handful of nodes, capture the steps above in a machine image
or in configuration management so that every node starts from the same state. Keep the
operating system release identical across nodes of the same role. Mixed releases make
package version pinning harder and complicate later maintenance.

## Final checklist

* Hostnames, MAC addresses and `product_uuid` values are unique.
* Swap is disabled and stays disabled after a reboot.
* The `br_netfilter` module is loaded and sysctl values are applied.
* Clocks are synchronized.
* Required ports are reachable between nodes.
* A container runtime is installed and its cgroup driver matches the kubelet.

## {{% heading "whatsnext" %}}

* Read [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).
* Read [Installing Kubernetes with kops](/docs/setup/production-environment/tools/kops/).
* Read [Installing Kubernetes with Kubespray](/docs/setup/production-environment/tools/kubespray/).
