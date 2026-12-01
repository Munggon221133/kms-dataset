---
title: Configuring the kubelet Resolver File
content_type: task
---

The kubelet configures DNS settings for Pods when it creates their sandboxes. The resolver file provides nameserver addresses, search domains, and options inherited by workloads that use node DNS settings. In environments where the host resolver file is managed or located at a nonstandard path, configure the kubelet to read the intended file.

## Set the resolver file path

Use the kubelet `--resolver-config` flag to set the DNS resolution file path, starting with Kubernetes v1.21; it replaces `--resolv-conf`.

```shell
kubelet --resolver-config=/run/systemd/resolve/resolv.conf
```

The example path is common on some systems using systemd-resolved, but the correct file depends on the node operating system. Inspect the file to ensure it contains reachable upstream nameservers and does not point to a local stub address inaccessible from Pod network namespaces.

For a kubeadm-managed node, configure kubelet using the cluster's supported configuration file or systemd drop-in. Avoid supplying the same option in multiple places, since later arguments may override earlier values. Apply a consistent resolver configuration to every node pool and restart kubelet using the host's normal service manager.

## Verify Pod DNS behavior

Create a test Pod and inspect its resolver configuration:

```shell
kubectl exec dns-check -- cat /etc/resolv.conf
kubectl exec dns-check -- nslookup kubernetes.default
```

A Pod using `ClusterFirst` should use cluster DNS for cluster records, with external lookups forwarded according to DNS add-on settings. A Pod using `Default` inherits node resolver settings, while `None` requires an explicit DNS configuration. Check the Pod's `dnsPolicy` when the observed resolver file does not match expectations.

## Troubleshoot safely

If Pods cannot resolve names, confirm that the configured file exists on each node and that its nameservers are reachable. Inspect CoreDNS endpoints, kubelet logs, CNI routing, and network policies. A resolver path change does not install a DNS server or change the cluster DNS Service address.

Avoid editing the host resolver file in a way that breaks node-level name resolution. Coordinate with the operating system's resolver service and keep a rollback copy of kubelet configuration. Validate changes on one node and check Pod readiness before applying them across a production cluster. If the file is generated dynamically, update the source configuration rather than modifying a transient copy that will be overwritten at reboot.

Some distributions generate resolver files from DHCP, VPN, or local forwarding services. Confirm that the path remains stable during network reconnects and that the kubelet sees the intended contents after the service updates them. A resolver file that is syntactically valid can still contain an unreachable nameserver or search domain that sends queries to the wrong place.
