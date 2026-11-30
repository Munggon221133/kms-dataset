---
title: Troubleshoot Service IP Allocation in a Dual-Stack Cluster
content_type: task
weight: 70
---

<!-- overview -->
This page shows how to inspect how a Service received its cluster IP, how to
tell whether an allocation problem comes from the address ranges or from the
Service itself, and how to avoid common mistakes when you work with several
address families.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

* A cluster with IPv4/IPv6 dual-stack networking enabled.
* `kubectl` configured to talk to that cluster.
* Read access to the control plane configuration, for example to the static
  Pod manifest of the kube-controller-manager.

<!-- steps -->

## Find the configured ranges

The address family of a Service defaults to the address family of the first
service cluster IP range, which is configured via the `--service-cluster-ip-range`
flag to the kube-controller-manager. The flag takes a comma-separated list, so
the order of the entries matters.

On a cluster created with kubeadm you can read the flag from the manifest:

```shell
sudo grep service-cluster-ip-range /etc/kubernetes/manifests/kube-controller-manager.yaml
```

A dual-stack value looks like this:

```
--service-cluster-ip-range=10.96.0.0/16,fd00:10:96::/112
```

The API server must be given the same list of ranges. If the two components
disagree, Services can be created with addresses that one of them rejects.

## Check a Service

List the cluster IPs that a Service holds, together with the family policy:

```shell
kubectl get svc my-service -o jsonpath='{.spec.ipFamilyPolicy}{"\n"}{.spec.clusterIPs}{"\n"}'
```

Compare the printed addresses with the ranges that you found in the previous
section. Every entry in `.spec.clusterIPs` must be inside one of the ranges.

## Find out how many addresses are left

Each range has a limited number of addresses. A small IPv6 prefix can be
used up as quickly as an IPv4 range of the same size, because the allocator
works on a bounded block of the range. To count the addresses that are in use,
list all Services and group them by family:

```shell
kubectl get svc --all-namespaces -o jsonpath='{range .items[*]}{.spec.clusterIPs}{"\n"}{end}'
```

Count the lines that hold an IPv4 address and the lines that hold an IPv6
address, and compare the totals with the size of each range. A `/24` IPv4
range provides roughly 250 usable addresses.

## Common errors

The following errors are seen most often when a Service cannot be created.

### The provided IP is not in the valid range

The error message names the address that was requested. This happens when you
set `.spec.clusterIP` by hand to an address that lies outside every configured
range. Remove the field, or choose an address inside the range.

### Failed to allocate a serviceIP: range is full

All addresses of the range for the requested family are in use. Delete Services
that are no longer needed, or add a larger range to the control plane
configuration. Adding a range requires a restart of the API server and of the
controller manager.

### Services with a family that the cluster does not offer

If a Service asks for `IPv6` in `.spec.ipFamilies` but the cluster has no IPv6
range, the request is rejected. Check the ranges before you create such a
Service.

## Headless Services

A headless Service, one with `.spec.clusterIP` set to `None`, does not hold an
address from any range. The `.spec.ipFamilies` field of a headless Service
only decides which kinds of addresses appear in the DNS records of its
endpoints. This is useful when you want clients to receive only IPv6 records
for a workload that runs on dual-stack nodes.

## Keep the examples portable

When you write manifests that are meant to be used in several clusters, avoid
hard-coding `.spec.clusterIP`. Leave the field empty and let the control plane
choose, or set `.spec.ipFamilies` and `.spec.ipFamilyPolicy` instead. This way
the same manifest works in a single-stack cluster and in a dual-stack cluster.

## {{% heading "whatsnext" %}}

* Read [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Read [Validate IPv4/IPv6 dual-stack](/docs/tasks/network/validate-dual-stack/)
* Read [Services](/docs/concepts/services-networking/service/)
