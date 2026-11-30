---
title: Choosing an Operating System for Cluster Nodes
content_type: concept
weight: 35
---

<!-- overview -->

The installation tools for Kubernetes run on a range of Linux distributions. This page
helps you decide which operating system to use for the machines in a production cluster,
and which properties of a distribution matter for day-to-day operation.

<!-- body -->

## Supported distributions

The installation tools support the following Linux families:

* Debian-based: Debian and Ubuntu. For Ubuntu, 18.04 is the oldest supported release.
* Red Hat-based: CentOS, RHEL and Oracle Linux.
* SUSE-based: openSUSE Leap.
* Container-focused: Flatcar Container Linux and Fedora CoreOS.

Use one distribution and release for all nodes of the same role. This keeps package versions,
kernel behavior and security patching consistent.

## Properties that matter

### Kernel version

Features such as cgroup v2, certain CNI plugins and eBPF-based networking depend on the
kernel. Check the kernel release on each node:

```shell
uname -r
```

Distributions that ship an older kernel might need a kernel from a different package
source before all networking features are available.

### Init system

All supported distributions use systemd. The kubelet and the container runtime run as
systemd services. Confirm that both start at boot:

```shell
systemctl is-enabled kubelet
systemctl is-enabled containerd
```

### Package management

Installers either use the distribution's package manager or download static binaries.
Pin the versions of `kubelet`, `kubeadm` and `kubectl` so that routine system upgrades
do not move them accidentally:

```shell
sudo apt-mark hold kubelet kubeadm kubectl
```

On Red Hat-based systems, use the `versionlock` plugin of the package manager for the same purpose.

### Immutable or minimal hosts

Container-focused distributions ship a read-only root file system and apply upgrades
by replacing the whole image. They reduce configuration drift, but you configure them
through provisioning files at first boot rather than by logging in to run commands.

## Hardware and resource guidelines

Whatever distribution you choose, each machine needs enough resources for the
control plane or worker role it serves.

| Role | CPU | Memory | Disk |
|------|-----|--------|------|
| Control plane | 2 or more cores | 2 GiB or more | 50 GiB or more |
| Worker | 2 or more cores | 2 GiB or more | 100 GiB or more |

etcd benefits from fast storage. Place its data directory on an SSD-backed volume
when the cluster holds many objects.

## Security hardening

Apply the same baseline to every node:

1. Keep the operating system packages patched on a regular schedule.
2. Disable password authentication for SSH and use key-based access.
3. Restrict access to the kubelet API port from outside the cluster network.
4. Enable the audit subsystem of the operating system for privileged commands.
5. Remove packages that the node does not need.

## Verifying a node before installation

Run these commands on a candidate machine and keep the output with your cluster records:

```shell
cat /etc/os-release
uname -r
free -h
df -h /var/lib
```

Compare the `VERSION_ID` field in `/etc/os-release` to the list of supported releases for
your installation tool before you continue.

## {{% heading "whatsnext" %}}

* Read [Installing kubeadm](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).
* Read [Installing Kubernetes with Kubespray](/docs/setup/production-environment/tools/kubespray/).
