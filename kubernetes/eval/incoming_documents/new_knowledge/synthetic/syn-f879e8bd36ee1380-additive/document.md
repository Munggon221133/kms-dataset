---
title: Troubleshooting Kubenet Pod Networking
content_type: concept
weight: 45
---

<!-- overview -->

This page collects practical techniques for inspecting and debugging pod
networking on nodes that use the kubenet network plugin. It adds hands-on
guidance to [Network Plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
and [Cluster Networking](/docs/concepts/cluster-administration/networking/).

<!-- body -->

## Background

Kubenet is a basic, Linux-only network plugin. It creates a Linux bridge on
each node named `cbr0` and a veth pair for every pod, with the host end of each
pair connected to the bridge. Kubenet does not implement cross-node
networking or network policy by itself. Nodes usually rely on a cloud provider
or on static routes for traffic between nodes.

The kubelet enables the plugin with `--network-plugin=kubenet`. The plugin
needs the `bridge`, `lo` and `host-local` CNI plugins, which must be present in
`/opt/cni/bin` or in the directory given by `--cni-bin-dir`.

## Check that the plugin is active

Run these commands on the node:

```shell
ps -ef | grep kubelet | grep -o 'network-plugin=[a-z]*'
ls /opt/cni/bin
```

If the kubelet does not report the plugin or the binaries are missing, pods
stay in `ContainerCreating` and the kubelet logs a message about the network
plugin not being ready.

## Inspect the bridge and the veth pairs

List the links on the node:

```shell
ip link show type bridge
ip link show type veth
```

To see which interfaces are attached to the bridge:

```shell
ip link show master cbr0
```

Each running pod contributes one veth interface to this list. A missing entry
for a pod that is running suggests that the pod sandbox was set up without the
plugin.

## Check addressing and routes

The pod CIDR assigned to the node is used by the `host-local` plugin to hand
out addresses. Confirm the range and the routes:

```shell
kubectl get node <node-name> -o jsonpath='{.spec.podCIDR}'
ip addr show cbr0
ip route
```

The bridge address should fall within the node's pod CIDR. Routes for
other nodes' pod CIDRs must exist on every node, or pod-to-pod traffic across
nodes fails.

## MTU problems

Large packets that disappear while small ones pass are a typical sign of an
MTU mismatch. By default the bridge MTU follows the smallest MTU of an enabled
interface on the host. You can force a value with the kubelet flag
`--network-plugin-mtu`:

```shell
kubelet --network-plugin=kubenet --network-plugin-mtu=1460
```

Choose a value that fits within the encapsulation overhead of your
infrastructure.

## Required kernel settings

The node must pass bridged traffic through iptables so that Services work:

```shell
sysctl net.bridge.bridge-nf-call-iptables
```

The value must be `1`. If it is `0`, load the `br_netfilter` module and set
the option in a file under `/etc/sysctl.d/`.

## Common symptoms

* Pods get no IP address: check that the node has a pod CIDR and that the
  controller manager runs with `--allocate-node-cidrs=true`.
* Pods reach the node but not other nodes: verify the routes between nodes.
* Pods cannot resolve Services: verify the bridge sysctl value above and the
  state of kube-proxy.
* Traffic is dropped at the host firewall: allow forwarding on the bridge
  interface.

## Gather data for a report

When you ask for help, include the output of the following commands from the
affected node:

```shell
ip -d link
ip route
iptables-save | head -n 100
journalctl -u kubelet --no-pager | tail -n 200
```

## {{% heading "whatsnext" %}}

* Read about [CNI plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/#cni).
* Review the [network model](/docs/concepts/cluster-administration/networking/).
