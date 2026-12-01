---
title: Understanding the kubenet Bridge
content_type: concept
---

The kubenet network plugin configures basic Pod networking by assigning addresses and setting up routes on a node. On Linux, the plugin creates a bridge interface that connects local Pod interfaces to the node network. The bridge is part of the host networking configuration and can be inspected with standard Linux tools.

## Bridge interface name

The Linux bridge created by kubenet is named `kbr0` starting with Kubernetes v1.21, replacing `cbr0`. The interface connects Pod-side virtual Ethernet devices and participates in forwarding traffic to the node's routing table. Other CNI plugins may create different interfaces, so first confirm which network implementation is active.

```shell
ip link show kbr0
ip address show kbr0
ip route
```

The bridge name alone does not prove that Pod networking is healthy. Check that the interface is up, has the expected address, and has routes for remote Pod CIDRs. Inspect kubelet and CNI logs if the bridge is missing or if Pods cannot communicate across nodes.

## Understand kubenet behavior

Kubenet is a simple networking option and relies on the host network and routing configuration for communication between nodes. It does not provide the same features as a full CNI plugin, such as network policy enforcement. The cluster's Pod CIDR allocation and node routes must be consistent with the plugin configuration.

When a Pod starts, the network plugin creates a pair of virtual interfaces and attaches the host-side interface to the bridge. Address assignment and route setup depend on the cluster configuration. Avoid manually deleting or renaming the bridge while Pods are using it; doing so can interrupt connectivity and leave stale interfaces.

## Troubleshoot connectivity

Check the interface, routes, and neighbor state on the node, then test DNS and Pod-to-Pod traffic from representative workloads. A local Pod can communicate successfully even when routes to other nodes are missing, so test across node boundaries. Review firewall rules and ensure the underlying network permits the required traffic.

If the network configuration is inconsistent, cordon and drain the node before applying a repair that may interrupt running Pods. Follow the supported plugin procedure and confirm new Pods receive valid addresses after the change. For clusters requiring network policy, advanced routing, or encryption, evaluate a CNI implementation that provides those capabilities rather than extending kubenet with ad hoc rules.
Keep the bridge interface name in node diagnostics and runbooks so responders can compare expected and observed network state. The interface can be recreated when the plugin configures networking, but manual recreation should follow the plugin rather than improvised host commands.
