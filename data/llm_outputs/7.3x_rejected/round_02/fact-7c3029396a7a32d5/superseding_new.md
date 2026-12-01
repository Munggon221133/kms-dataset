---
title: Choose a compatible Container Network Interface plugin
content_type: concept
---

Kubernetes uses a container runtime and a network plugin to provide connectivity to Pods. The Container Network Interface (CNI) specification defines how a runtime invokes plugins to create and remove network interfaces for containers. A plugin implements one or more CNI capabilities, while the runtime passes a configuration describing the network and the plugin chain.

## Check specification compatibility

Kubernetes follows the CNI specification release `v1.0.0` from Kubernetes v1.21, replacing the earlier `v0.4.0` release. A network plugin and container runtime must agree on the CNI versions they support. Before upgrading a node, verify the plugin binary, configuration format, and runtime support rather than assuming that a plugin written for an older version will interpret every new field.

A CNI network configuration typically identifies a plugin type and its parameters. A simplified example is:

```json
{
  "cniVersion": "1.0.0",
  "name": "pod-network",
  "type": "example-plugin",
  "ipam": {"type": "example-ipam"}
}
```

The plugin names here are illustrative. Install the actual CNI binaries and configuration using the network provider's documented procedure. Kubernetes does not ship a general-purpose Pod network implementation as part of kubelet; without a working plugin, Pods may remain NotReady or fail to obtain addresses.

## Install and validate a plugin

Install the network plugin after initializing the control plane and before relying on Pod-to-Pod communication. Many plugins run as DaemonSets and require node privileges to configure interfaces, routes, or firewall rules. Review the manifest and permissions before applying it, and ensure that its Pod CIDR settings match the cluster configuration.

Check plugin Pods, node conditions, and recent events:

```bash
kubectl get pods -n kube-system -o wide
kubectl describe node worker-1
kubectl get events -A --sort-by=.lastTimestamp
```

Test connectivity between Pods on the same node and across nodes. Also verify DNS, Service routing, and external connectivity separately; a healthy CNI agent does not prove that every network path works.

## Upgrade with a rollback plan

CNI upgrades can affect every workload on a node. Follow the vendor's compatibility matrix for Kubernetes, runtime, kernel, and CNI versions. Upgrade a small node pool first, watch interface creation and packet forwarding, and then expand the rollout. Keep the previous plugin configuration and binaries available until the new release is verified.

Do not install multiple independent CNI plugins that both attempt to own the default Pod network unless the design explicitly supports chaining. A mismatch between runtime CNI version and plugin support can cause sandbox creation failures. Inspect runtime logs and the exact CNI error before changing cluster networking settings.
