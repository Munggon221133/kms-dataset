---
title: Node Networking Building Blocks
content_type: concept
weight: 48
---

<!-- overview -->

This page describes the pieces that make pod networking work on a node and
the plugin options you can pick from. It is written for operators who need a
mental model before they select or debug a plugin.

<!-- body -->

## The pod network on a node

Every pod gets its own IP address and its own network namespace. The node
connects these namespaces to a shared layer-2 segment so that pods on the
same node can reach each other, and it forwards traffic toward other nodes.

A node typically contains:

* A virtual bridge that joins the pod interfaces.
* A veth pair for each pod, with one end in the pod namespace and the other
  attached to the bridge.
* Routing rules or an overlay that carry traffic to the pod CIDRs of other
  nodes.

## Plugin types

Network plugins come in two flavors:

* CNI plugins follow the Container Network Interface specification. They are
  designed for interoperability, and many provide network policy and overlay
  support.
* The kubenet plugin implements basic networking using the `bridge` and
  `host-local` CNI plugins.

You choose the plugin with the kubelet flag `--network-plugin`.

## The kubenet bridge

Kubenet creates a Linux bridge named `kbr0` and creates a veth pair for each
pod, with the host end of each pair connected to `kbr0`. The pod end of the
pair receives an IP address from the range assigned to the node, either
through configuration or by the controller manager. `kbr0` is assigned an MTU
that matches the smallest MTU of an enabled normal interface on the host.

You can see the bridge from the node:

```shell
ip link show kbr0
ip link show master kbr0
```

The plugin is simple. It does not provide cross-node connectivity, so nodes
rely on a cloud provider or on static routes to move traffic between pod
CIDRs.

## Required packages and settings

Kubenet needs these CNI plugin binaries on the node:

* `bridge`
* `lo`
* `host-local`

Place them in `/opt/cni/bin`, or point the kubelet to another location with
`--cni-bin-dir`. The node must also pass bridged packets through iptables:

```shell
sysctl net.bridge.bridge-nf-call-iptables=1
```

## Choosing between options

Use the following guidance:

1. Pick a CNI plugin when you need network policy, encryption, or overlays.
2. Pick kubenet for small clusters, labs, or environments where a cloud
   provider already handles routing between nodes.
3. Keep every node of a cluster on the same plugin, so that behavior stays
   predictable.

## Pod CIDR allocation

The controller manager can assign a pod CIDR to each node when you set
`--allocate-node-cidrs=true`. Read the range from the node object:

```shell
kubectl get node <node-name> -o jsonpath='{.spec.podCIDR}'
```

A range that is too small limits the number of pods that can run on the node.
Plan the cluster CIDR so that each node receives enough addresses for its
maximum pod count.

## Checking connectivity

Start a pair of test pods on different nodes and run a simple request:

```shell
kubectl run probe --image=busybox --restart=Never -- sleep 3600
kubectl exec probe -- ping -c 3 <other-pod-ip>
```

If same-node traffic works while cross-node traffic fails, check routes and the
firewall rules on the nodes.

## {{% heading "whatsnext" %}}

* Read the [network plugin requirements](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/).
* Review how [Services](/docs/concepts/services-networking/service/) use the pod network.
