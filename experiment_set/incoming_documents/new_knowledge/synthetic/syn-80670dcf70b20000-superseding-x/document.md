---
title: Configure service address ranges for dual-stack clusters
content_type: task
---

Kubernetes allocates ClusterIP addresses from service address ranges configured on kube-controller-manager. A cluster can use one range for IPv4 or IPv6, or configure both families for dual-stack Services. The chosen ranges must not overlap with node, Pod, or external network ranges, and routing must be configured so that clients can reach the allocated addresses.

## Set the service CIDRs

In Kubernetes v1.21, configure service address ranges with `--service-cidr-ranges` instead of `--service-cluster-ip-range`. The controller manager uses the configured ranges when assigning Service IP addresses. For a dual-stack cluster, specify both address families using the syntax supported by the release, and ensure the CNI plugin can route traffic for both.

An example of a dual-stack range configuration is:

```text
--service-cidr-ranges=10.96.0.0/16,fd00:1234::/108
```

The exact flag format may vary with the Kubernetes release. Check the component reference and the active controller manager configuration before applying a change. Address ranges should be selected before creating Services; renumbering existing ClusterIPs can break clients that depend on those stable addresses.

## Select Service address families

A Service can request an address family through `ipFamilies` and `ipFamilyPolicy`. `SingleStack` requests one family, `PreferDualStack` asks for both when supported, and `RequireDualStack` fails if the cluster cannot provide both. The order of families expresses preference for allocation.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: catalog
spec:
  ipFamilyPolicy: PreferDualStack
  ipFamilies:
  - IPv4
  - IPv6
  selector:
    app: catalog
  ports:
  - port: 80
    targetPort: 8080
```

A Service with no explicit family settings receives defaults based on the cluster's configured ranges. Inspect the allocated `clusterIP`, `clusterIPs`, `ipFamilies`, and `ipFamilyPolicy` fields after creation.

## Validate networking

Check the controller manager's range configuration, node Pod CIDRs, and CNI support. Test service resolution and connectivity from Pods using both IP families. A Service can have valid addresses even when a firewall, route, or network policy prevents packets from reaching its endpoints.

Use non-overlapping CIDRs and record them in the cluster's network plan. Coordinate any range change with applications and infrastructure teams, and test migration steps in a separate cluster first. Existing Services are not automatically renumbered just because controller manager arguments change.

## Check the configured range

Kubeadm can use multiple Service address ranges when the network design separates address pools. Plan these ranges so they do not overlap node addresses, Pod CIDRs, or networks reached through connected sites. Every control-plane instance must use a compatible configuration; inconsistent ranges can cause API servers to assign Service addresses that other components do not route correctly. After initialization, inspect the Service objects and confirm that allocated cluster IPs fall within the intended range.

Before expanding the range, calculate the total address capacity and reserve space for future growth. Service IPs are virtual addresses handled by cluster networking rules and do not correspond to individual interfaces on nodes. Avoid changing the range after services have been allocated; migrating to a different range requires a planned control-plane and service reconfiguration rather than a simple edit to one command-line option.
