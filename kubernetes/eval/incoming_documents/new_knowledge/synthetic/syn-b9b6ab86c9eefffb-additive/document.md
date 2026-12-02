---
title: Planning Address Ranges for a kubeadm Cluster
content_type: concept
weight: 45
---

<!-- overview -->
Before you create a cluster with kubeadm, you choose several address ranges. The ranges for Pods, Services and nodes must not overlap, and they are hard to change after the cluster is running. This page explains how the ranges relate to each other and what to check before you run `kubeadm init`.

<!-- body -->

## The three ranges

A cluster uses three kinds of addresses:

* **Node addresses** come from the network that your machines are attached to. You do not configure them in kubeadm.
* **Service addresses** are virtual IPs that kube-proxy or the network plugin routes to backends. kubeadm uses the range `10.96.0.0/12` unless you choose a different one with `--service-cidr`.
* **Pod addresses** are assigned to Pods. Each node receives a slice of the Pod range, and the Pods on that node take addresses from the slice.

The ranges must be distinct from each other, and none of them may overlap with the networks that your nodes use to reach each other, your load balancer or your corporate network.

## What the Pod range controls

When you pass `--pod-network-cidr` to `kubeadm init`, kubeadm uses the value to configure the control plane components:

* The kube-controller-manager receives the value as its cluster CIDR.
* The controller manager is told to allocate a range to every node.
* Each node object receives a `podCIDR` field with its slice of the range.

You can inspect the slice that a node received with:

```shell
kubectl get node <node-name> -o jsonpath='{.spec.podCIDR}'
```

If the field is empty, the cluster was created without a Pod range, and network plugins that depend on the node allocation do not work until you provide one.

## Size of each node slice

The slice for each node is a subnet of the cluster Pod range. By default, an IPv4 cluster gives each node a `/24`, which allows roughly 250 Pods per node. This has a direct effect on how large the cluster can grow.

| Pod range | Slice per node | Number of nodes |
|---|---|---|
| `/16` | `/24` | 256 |
| `/14` | `/24` | 1024 |
| `/12` | `/24` | 4096 |

If you want a larger or smaller slice, set the node mask size on the controller manager through the kubeadm configuration file. A smaller slice allows more nodes but fewer Pods on each node. Check the maximum number of Pods per node that you plan to run before you decide.

## Check for overlaps

Perform these checks on each node before you run `kubeadm init` or `kubeadm join`:

1. List the routes of the machine:

   ```shell
   ip route
   ```

2. Compare every route with the Pod range and the Service range that you plan to use.

3. If a route overlaps, choose a different range for the cluster. Do not renumber the machines unless you must.

An overlap causes traffic to a Pod to leave through the wrong interface. The symptom is usually that Pods on one node cannot reach Pods on another, while Pods on the same node work.

## Match the network plugin

Some network plugins ship with a default Pod range in their manifest. If the range of the plugin differs from the range that you gave to kubeadm, the nodes and the plugin disagree about which addresses are valid. Edit the manifest of the plugin before you apply it, so that it uses the same range as the cluster. Read the documentation of the plugin, because a few plugins allocate addresses on their own and ignore the slice stored in the node object.

## Dual-stack clusters

A dual-stack cluster needs one range for each IP family. Supply both ranges, separated by a comma, for the Pod range and for the Service range. Each node then receives one slice from each family. The default size of the slice for IPv6 differs from IPv4, so check the documentation of your plugin for the supported values.

## Verify after creation

After the cluster is up, check that the ranges are applied:

```shell
kubectl cluster-info dump | grep -m 3 -E "cluster-cidr|service-cluster-ip-range"
kubectl get nodes -o custom-columns=NAME:.metadata.name,PODCIDR:.spec.podCIDR
```

Each node should list a slice of the Pod range, and no two nodes should share a slice.

## {{% heading "whatsnext" %}}

* Read about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
* Read about [highly available topology options](/docs/setup/production-environment/tools/kubeadm/ha-topology/).
* Read about [cluster networking](/docs/concepts/cluster-administration/networking/).
