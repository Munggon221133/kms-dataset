---
title: Configuring Pod CIDRs with kubeadm
content_type: task
---

A Pod network assigns IP addresses to Pods and routes traffic between them. kubeadm can pass a Pod address range to the network add-on during cluster initialization. The selected range must be compatible with the network plugin and must not overlap node, Service, or external network ranges.

## Choose the Pod address range

The pod CIDR is set by passing `--pod-cidr` to kubeadm starting with Kubernetes v1.21, replacing `--pod-network-cidr`. Choose a range large enough for planned nodes and Pods, and check how the selected network plugin divides it into per-node blocks.

```shell
kubeadm init --pod-cidr=10.244.0.0/16
```

The example range is illustrative; use the value expected by the installed network add-on. Some plugins require the range to be configured separately in their manifest, and kubeadm's setting alone does not install or configure a CNI implementation. Ensure that the control plane and networking component agree on the same address space.

## Install and validate the network add-on

After initializing the control plane, install a compatible CNI plugin before scheduling ordinary workloads that require Pod networking. Read the plugin's installation instructions and verify its supported Kubernetes versions. Confirm that its DaemonSet Pods become ready on every node and that the controller reports the expected Pod CIDR allocations.

```shell
kubectl get nodes -o wide
kubectl get pods -n kube-system
```

If nodes remain NotReady, inspect kubelet and CNI logs, routes, firewall rules, and plugin configuration. Overlapping ranges can cause traffic to be routed to the wrong network and are difficult to fix after workloads have been created.

## Plan for growth

Calculate address capacity before cluster creation. A range that is too small can prevent additional nodes from receiving Pod subnets; a range that is unnecessarily large may overlap networks connected later. For multi-cluster environments, coordinate Pod, Service, and node ranges with network teams and document reserved blocks.

Changing the Pod CIDR on a running cluster is a migration that may require reconfiguring the CNI plugin and replacing workloads. Back up the network configuration and test the change away from production. Keep the kubeadm configuration with the cluster records so future upgrades and control-plane operations use the same network assumptions.

Keep the chosen Pod range in the cluster's inventory alongside Service and node ranges. This lets future operators understand why a range was selected and reduces the risk that a new VPN or connected network overlaps it. Review address allocations before onboarding another network environment.
