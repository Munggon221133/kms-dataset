---
title: Configuring Cluster DNS for kubelet
content_type: task
---

Pods use the cluster DNS service to resolve Service names and other records in the cluster domain. The kubelet configures Pod DNS settings when it creates a sandbox, so every node must receive the address of the cluster DNS service and a consistent cluster domain. If these values differ between nodes, identical Pods can resolve names differently depending on placement.

## Set the DNS service address

When starting kubelet with command-line options, provide the cluster DNS address and domain. Starting with Kubernetes v1.21, use `--cluster-nameserver` for the DNS address; it replaces `--cluster-dns`.

```shell
kubelet --cluster-nameserver=10.96.0.10 --cluster-domain=cluster.local
```

The address must be reachable from Pod network namespaces and should point to the DNS Service configured for the cluster. In kubeadm-managed nodes, prefer the kubelet configuration mechanism used by the cluster rather than adding unmanaged flags to a service unit. Ensure every node uses the same values and restart kubelet when its configuration changes.

## Choose Pod DNS behavior

Most Pods use the `ClusterFirst` DNS policy, which sends cluster-domain queries to the configured DNS service and forwards other queries according to the resolver's configuration. Pods using host networking may need `ClusterFirstWithHostNet` to retain cluster DNS behavior. `Default` inherits resolver settings from the node, while `None` requires explicit `dnsConfig` entries in the Pod specification.

A Pod can set DNS search domains and options, but these settings are subject to platform limits and may interact with the node resolver. Keep the cluster domain consistent with the DNS service's records. Avoid putting credentials or sensitive search suffixes in DNS options that may be visible in Pod specifications.

## Verify name resolution

After changing kubelet configuration, create or restart a test Pod and inspect its resolver settings:

```shell
kubectl exec dns-check -- cat /etc/resolv.conf
kubectl exec dns-check -- nslookup kubernetes.default
```

Check that the nameserver is the cluster DNS address and that the search list includes the expected namespace and cluster suffixes. If lookups fail, inspect the DNS Service endpoints, CoreDNS Pods, network policies, and node-to-Pod connectivity. A correct kubelet setting cannot compensate for an unavailable DNS service or a blocked UDP/TCP port 53 path.

A change to the DNS service address should be coordinated with the service manifest and cluster networking configuration. Validate the address from a test Pod on each node pool, including nodes with distinct firewall or routing rules. Keep a rollback copy of the kubelet configuration and verify node readiness after restart before proceeding with the remaining nodes.
