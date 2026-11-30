---
title: Extending Pod Networking with CNI
content_type: concept
weight: 46
---

<!-- overview -->

Kubernetes delegates the setup of Pod networking to plugins that follow a common interface. This page describes how that integration works, what a plugin has to provide, and how to choose and operate a plugin for your cluster.

<!-- body -->

## The plugin interface

Kubernetes follows the v0.3.1 release of the CNI specification. A conforming plugin is an executable that the container runtime calls with a small set of operations and a JSON configuration. The core operations are:

* `ADD`, which attaches a container to a network
* `DEL`, which detaches it and releases its resources
* `VERSION`, which reports the specification versions the plugin supports

A plugin reads its configuration from standard input and its context, such as the container identifier and the network namespace path, from environment variables. It writes a JSON result to standard output.

## What a plugin has to do

When the runtime calls `ADD`, a plugin typically:

1. Creates a network interface inside the Pod's network namespace.
2. Obtains an IP address, often by calling a separate address management plugin.
3. Configures routes so that the Pod can reach other Pods and external destinations.
4. Returns the interface, address and route details to the caller.

On `DEL`, the plugin reverses these steps and must succeed even if some of the state is already gone.

## Where files live

The kubelet reads plugin configuration from a configuration directory and looks for plugin executables in a binary directory. Both locations can be set with kubelet options. Keep these directories under configuration management, so that every node in a pool holds the same files.

## Choosing a plugin

Plugins differ in how they connect Pods. Common approaches include:

* **Bridge-based networking.** Pods on a node attach to a Linux bridge. This is simple and works well for small clusters.
* **Routed networking.** Each node advertises the Pod address range it owns, and traffic between nodes is routed without encapsulation.
* **Overlay networking.** Traffic between nodes is encapsulated, which works across networks that do not route Pod addresses.
* **Cloud-provider networking.** Pod addresses come directly from the virtual network of a cloud provider.

Consider these questions during selection:

1. Does the plugin enforce NetworkPolicy, or do you need a separate component for that?
2. What is the overhead of the data path, and does your workload tolerate it?
3. How does the plugin allocate addresses, and how large is the Pod address range?
4. What is the operational model: a daemon on each node, a central controller, or both?

## Operating a plugin

A plugin is critical infrastructure. If it fails on a node, additional Pods on that node cannot start. Plan for these cases:

* Run the plugin's node agent with a restart policy and resource requests so that it is not evicted under pressure.
* Monitor the agent and alert when it stops reporting.
* Upgrade one pool of nodes at a time, and verify Pod startup before moving on.
* Keep a rollback path for the configuration files.

## Validating a node

After installing a plugin, create two Pods on different nodes and check three paths: Pod to Pod, Pod to Service and Pod to an external address. Repeat the test whenever you change the plugin configuration. A short script that runs these checks saves time on every later change.

## Using more than one network

Some workloads need an extra interface, for example for storage or high-performance traffic. A meta-plugin can attach additional interfaces to a Pod by calling further plugins. Document which Pods receive extra interfaces, and make sure that routing on those interfaces does not interfere with the default route.

## Windows nodes

Windows nodes use plugins written for the Windows networking stack. Check the capabilities of the plugin before you schedule Windows workloads, because not every feature of the Linux plugins is available there.

## {{% heading "whatsnext" %}}

* Read about [network plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
* Read about [extending Kubernetes](/docs/concepts/extend-kubernetes/)
