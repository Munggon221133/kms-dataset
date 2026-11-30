---
title: Planning Cluster Networking Add-ons
content_type: concept
weight: 130
---

<!-- overview -->

A cluster needs a few networking add-ons before applications can find and reach each other.
This page lists the add-ons most clusters run, what each one provides, and how to check
that they are healthy.

<!-- body -->

## Add-ons at a glance

| Add-on | Purpose | Typical namespace |
|--------|---------|-------------------|
| Network plugin | Gives each Pod an IP address and connects Pods across nodes | `kube-system` |
| Cluster DNS | Resolves Service and Pod names | `kube-system` |
| kube-proxy | Programs Service virtual IPs on each node | `kube-system` |
| Ingress controller | Routes external HTTP traffic to Services | its own namespace |

## Cluster DNS

CoreDNS is the default DNS server from Kubernetes version 1.14. A cluster created with
kubeadm installs it as a Deployment named `coredns` in the `kube-system` namespace, and it is
exposed through a Service called `kube-dns`. Pods receive the ClusterIP of that Service as
their `nameserver`.

List the DNS Pods with:

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
```

The behavior of CoreDNS is controlled by a ConfigMap called `coredns` in the same namespace.
Edit it to add stub domains or upstream resolvers:

```shell
kubectl edit configmap coredns --namespace=kube-system
```

CoreDNS reloads its configuration automatically when the ConfigMap is edited, so a restart
of the Pods is normally not required.

## Network plugin

The network plugin implements the Kubernetes network model: every Pod can reach every
other Pod without address translation. Choose a plugin according to the features you need,
such as support for NetworkPolicy, encryption between nodes, or an overlay-free routing mode.

Verify that the plugin is running on every node:

```shell
kubectl get pods --namespace=kube-system -o wide
```

A node that stays in the `NotReady` state is often missing its network plugin configuration
in `/etc/cni/net.d`.

## kube-proxy

kube-proxy runs on each node and implements Services. It supports several modes, including
`iptables` and `ipvs`. The mode is set in the kube-proxy configuration file or ConfigMap.

Check the active mode by reading the proxy log:

```shell
kubectl logs --namespace=kube-system -l k8s-app=kube-proxy --tail=10
```

## Ingress controller

An Ingress controller is not installed by default. Deploy one when you need host-based or
path-based routing for HTTP traffic. Several controllers can run in one cluster; use the
`ingressClassName` field of an Ingress to select between them.

## Health checklist

Run through these checks after you install or modify any add-on:

1. All add-on Pods are `Running` and have no recent restarts.
2. A test Pod can resolve `kubernetes.default.svc.cluster.local`.
3. A test Pod can open a connection to a Service in another namespace.
4. Nodes report `Ready`.

A minimal resolution test looks like this:

```shell
kubectl run -it --rm dnstest --image=busybox:1.28 --restart=Never -- nslookup kubernetes.default
```

If the lookup fails, inspect the DNS Pod logs and the `coredns` ConfigMap first, then
look at the network plugin.

## {{% heading "whatsnext" %}}

* Read [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read [Network Policies](/docs/concepts/services-networking/network-policies/).
