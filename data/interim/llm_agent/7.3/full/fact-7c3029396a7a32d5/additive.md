---
title: Writing and Chaining CNI Configurations
content_type: concept
weight: 45
---

<!-- overview -->

Container Network Interface (CNI) plugins configure the network of Pods on a node. This page explains how a CNI configuration file is structured, how several plugins can be chained, and how to test a configuration before you roll it out to a cluster.

<!-- body -->

## Specification version

Kubernetes follows the v0.4.0 release of the CNI specification. Each configuration file declares the specification version it was written for in a `cniVersion` field. The runtime passes this value to the plugin, and the plugin must support it.

Declaring the version explicitly is good practice. A plugin that receives a version it does not support reports an error instead of guessing, which makes mismatches easy to spot.

## Structure of a configuration list

A node can use a single plugin configuration or a configuration list that chains several plugins. A list has a name, a version and an ordered array of plugins:

```json
{
  "cniVersion": "0.4.0",
  "name": "example-net",
  "plugins": [
    {
      "type": "bridge",
      "bridge": "cni0",
      "isGateway": true,
      "ipMasq": true,
      "ipam": {
        "type": "host-local",
        "subnet": "10.244.0.0/24"
      }
    },
    {
      "type": "portmap",
      "capabilities": {"portMappings": true}
    }
  ]
}
```

The first plugin in the list creates the interface and assigns an address. Later plugins receive the result of earlier ones and add behaviour, such as port mapping or bandwidth limits.

## How chaining works

When a Pod starts, the runtime invokes the plugins in list order. Each plugin receives the configuration together with the result from the plugin before it, and returns an updated result. When the Pod is removed, the runtime invokes the plugins in reverse order, so that each plugin can undo what it did.

Because teardown runs in reverse, a plugin must tolerate being asked to remove state that is already gone. Plugins that fail on a missing resource can leave a node unable to clean up after a Pod.

## Capabilities

A plugin can advertise capabilities, such as port mappings or bandwidth settings. The runtime passes the matching data to a plugin only if the configuration enables the capability for that plugin, as the `portmap` entry above does. Keep capability flags only on plugins that need them.

## File naming and ordering

The kubelet reads the configuration directory and loads files in lexical order of their names. Where several files exist, the first one is used. Many operators prefix file names with a number, for example `10-example.conflist`, so that the intended file always sorts first.

Remove stale files from the directory when you switch network providers. A leftover file with an earlier name can silently take priority over the file you meant to use.

## Testing a configuration

Test on a single node before you change a cluster:

1. Place the configuration file in the configuration directory of a test node.
2. Confirm that the plugin binaries named in the file exist in the binary directory.
3. Start a Pod on that node and check that it receives an address.
4. Test connectivity to another Pod, to a Service and to an external address.
5. Delete the Pod and check that the interface and address are released.

You can also invoke a plugin by hand with the environment variables that the specification defines, and pass the configuration on standard input. This exercises the plugin without involving the kubelet.

## Diagnosing failures

* A Pod stuck in container creation often points to a missing plugin binary or a configuration file that fails to parse.
* A Pod with no address usually means the IP address management plugin ran out of addresses in its range.
* Pods that can reach each other on one node but not across nodes suggest a routing or encapsulation problem outside the plugin chain.

Kubelet and container runtime logs include the plugin error output, which normally names the failing step.

## {{% heading "whatsnext" %}}

* Read about [network plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
* Read about the [cluster networking model](/docs/concepts/cluster-administration/networking/)
