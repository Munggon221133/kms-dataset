---
title: Planning DNS for a Production Cluster
content_type: concept
weight: 35
---

<!-- overview -->
Cluster DNS is one of the first services that workloads rely on. This page describes the
decisions to make when planning DNS for a production cluster, and how the settings on
each node fit together.

<!-- body -->

## What cluster DNS provides

Pods resolve Service names and other cluster names through a DNS service that runs inside
the cluster. Each Pod receives a `resolv.conf` file that points at this service, so every
node must agree on where the service lives.

The kubelet writes this file for each Pod. It is given the DNS service address when it starts,
using the `--cluster-dns` flag, and the cluster domain using `--cluster-domain`.

## Settings that must agree

Several settings have to match across the control plane, the DNS add-on and the kubelets:

* the Service CIDR, from which the DNS Service takes its virtual IP,
* the DNS Service address passed to every kubelet,
* the cluster domain, usually `cluster.local`.

If the address given to the kubelets is not inside the Service CIDR, or does not match the
address of the DNS Service, Pods fail to resolve names even though the DNS Pods are healthy.

## Passing more than one DNS address

The `--cluster-dns` flag accepts a comma-separated list. When several addresses are given,
the kubelet writes each of them as a `nameserver` entry in the Pod's `resolv.conf`, in the order
supplied.

```shell
kubelet --cluster-dns=10.96.0.10,10.96.0.11 --cluster-domain=cluster.local
```

Note that most resolvers read at most three `nameserver` lines, so extra entries beyond
the third are ignored by the resolver library in the container.

## Pod DNS policy and the kubelet setting

The kubelet address is only used for Pods whose `dnsPolicy` field makes use of cluster DNS.
The relevant policies are:

* `ClusterFirst`, the default, which sends names outside the cluster domain to the upstream resolver,
* `ClusterFirstWithHostNet`, for Pods that use `hostNetwork`,
* `Default`, which inherits the node's own resolver configuration and ignores cluster DNS,
* `None`, which leaves all settings to the `dnsConfig` field of the Pod.

A Pod that uses the `hostNetwork` setting with the default policy does not use cluster DNS. This is
a frequent cause of confusion when a host-networked Pod cannot resolve a Service name.

## Node-local caching

For large clusters, run a caching agent on each node. The agent listens on a link-local address
and forwards cache misses to the cluster DNS Service. When you adopt it, the address that
the kubelet receives is the link-local address of the agent, not the address of the DNS Service.

Benefits of a node-local cache include:

* fewer connections tracked in the node's connection table,
* lower latency for repeated lookups,
* continued answers for cached names if the DNS Pods are briefly unavailable.

## Verifying the configuration

On a node, you can check what the kubelet was started with:

```shell
ps -ef | grep kubelet
```

From inside a Pod, check the resolver file and run a lookup:

```shell
kubectl exec -it dns-test -- cat /etc/resolv.conf
kubectl exec -it dns-test -- nslookup kubernetes.default
```

The first `nameserver` line should show the address supplied to the kubelet.

## Operational advice

* Treat the DNS address as a fixed part of the cluster design, since it is copied into every node.
* Run at least two replicas of the DNS Pods, spread across nodes.
* Monitor the DNS Pods and alert on rising error rates.
* Test name resolution from a Pod after changing any of the settings above.

## {{% heading "whatsnext" %}}

* Read [Customizing the kubelet using kubeadm](/docs/setup/production-environment/tools/kubeadm/kubelet-integration/).
* Read [Debug Services](/docs/tasks/debug-application-cluster/debug-service/).
