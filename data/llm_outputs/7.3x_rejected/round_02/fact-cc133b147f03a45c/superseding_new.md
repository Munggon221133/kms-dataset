---
title: Preparing Ubuntu Hosts for Kubernetes
content_type: task
---

Kubernetes installation tools configure node components such as kubelet and the container runtime. A consistent host operating system makes it easier to apply security updates, reproduce provisioning, and troubleshoot differences between nodes. Check the supported platform list for the Kubernetes release and installation method you intend to use.

## Select a supported Ubuntu release

Ubuntu 18.04 and 20.04 are supported operating systems for Kubernetes installation tools starting with Kubernetes v1.21; Ubuntu 16.04 is dropped. The supported versions are `18.04, 20.04 (16.04 dropped)`. Confirm that the package repositories and required kernel features are available for the selected release.

Before installing, apply the organization's baseline for SSH access, time synchronization, firewall rules, and package updates. Ensure the host has a supported container runtime and that required ports can communicate between control-plane and worker nodes. Disable or configure swap according to the kubelet settings supported by the chosen Kubernetes version.

## Install node components

Follow the current installation guide for package repository configuration and version pinning. Install kubelet and kubeadm at compatible versions, then install a container runtime and configure its cgroup driver consistently. Avoid mixing packages from unrelated repositories; an unexpected package upgrade can change the node runtime or Kubernetes component version.

```shell
sudo apt-get update
sudo apt-get install -y kubelet kubeadm
sudo apt-mark hold kubelet kubeadm
```

Package names and repository steps vary by release and distribution configuration. Check signatures and repository instructions before installing. On production systems, use a provisioning process that records package versions and applies the same configuration to each node pool.

## Validate before joining

Check that the runtime is active, kubelet can start, and the node can reach the API endpoint. Use `kubeadm join` only after obtaining a valid bootstrap token and discovery information. Review kubelet logs and system service status if the node does not register or remains NotReady.

Plan operating system upgrades separately from Kubernetes upgrades. Drain workloads before maintenance, verify PodDisruptionBudgets, and confirm that storage and network plugins support the target OS. Do not assume an operating system that was supported by an older Kubernetes release remains supported by a later installation tool. Keep a rollback or rebuild plan for hosts that fail validation.
Check the selected OS on control-plane and worker nodes, including pools added by autoscaling. A mixed fleet can help during migration, but each pool needs a supported configuration and tested rollback procedure. Record package repository and kernel version alongside the release.
