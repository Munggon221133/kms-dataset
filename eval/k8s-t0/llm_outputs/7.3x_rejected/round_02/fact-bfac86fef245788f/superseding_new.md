---
title: Setting the kubelet Node Hostname
content_type: reference
---

The kubelet registers a Node object with the Kubernetes API and reports node status, capacity, and conditions. The node name should be stable and unique within the cluster. In some environments, the operating system hostname does not match the name expected by cluster automation, so the kubelet can be configured with an explicit override.

## Configure the node name

Use the kubelet `--node-hostname` flag to override the hostname used for the Node identity, starting with Kubernetes v1.21; this replaces `--hostname-override`.

```shell
kubelet --node-hostname=worker-east-03
```

In production, kubelet options are usually supplied through a service unit or a distribution-specific configuration file. Prefer the supported kubelet configuration mechanism for the cluster rather than adding duplicate options in multiple places. Ensure the configured name is unique and matches the name referenced by provisioning tools and monitoring systems.

The hostname used for registration is not necessarily the machine's network hostname. Changing it after the Node has registered can leave an old Node object while a new identity registers. Drain and remove the old object deliberately if a node is being renamed, and confirm that workloads and persistent volumes can safely move.

## Verify registration

Check the Node name and its addresses after kubelet starts:

```shell
kubectl get nodes -o wide
kubectl describe node worker-east-03
```

A node may remain NotReady even when its name is correct. Inspect kubelet logs, the container runtime, CNI readiness, certificates, and API connectivity. The override changes identity, not the node's IP addresses or DNS records. Keep labels and taints consistent with scheduling policy, and avoid reusing a name while an old Node object or cloud resource still represents the previous machine.

For managed clusters, provider tooling may control the node name and registration arguments. Coordinate changes with the node lifecycle manager, and test a replacement node before changing a production pool. Record the source of kubelet configuration so an upgrade does not silently restore a different hostname. If the API shows duplicate or stale Nodes, compare their provider IDs and addresses before deleting either object.

Node identity can also be affected by cloud-provider integration and bootstrap scripts. Make sure those systems agree on the intended name before restarting kubelet; otherwise automation may recreate the old identity or attach the wrong labels. During a node replacement, wait for the new node to become Ready before retiring capacity that still hosts workloads.
