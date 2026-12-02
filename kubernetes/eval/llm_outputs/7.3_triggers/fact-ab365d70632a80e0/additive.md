---
title: Cluster DNS Names and Search Domains
content_type: concept
weight: 95
---

<!-- overview -->

Workloads in a cluster find each other through DNS names. This page explains how those
names are built, where the cluster domain suffix comes from, and how the resolver
configuration inside a Pod makes short names work.

<!-- body -->

## Anatomy of a cluster DNS name

A Service in the namespace `my-ns` called `my-svc` gets a fully qualified name made of
four parts:

```
my-svc.my-ns.svc.cluster.local
```

* `my-svc` is the Service name.
* `my-ns` is the namespace.
* `svc` marks the name as a Service record.
* `cluster.local` is the cluster domain, which by default is `cluster.local`.

Pods get records of a similar shape, with `pod` in place of `svc`.

## Where the cluster domain is configured

The cluster domain is not stored in an API object. It is configured in two places that
have to agree with each other:

* The DNS add-on (CoreDNS), through the zone named in its Corefile, for example the
  `kubernetes` plugin block.
* The kubelet, through the `--cluster-domain` flag or the `clusterDomain` field of the
  kubelet configuration file.

The kubelet uses its value to write the DNS search path into each Pod. If the two values
disagree, short names resolve incorrectly or not at all.

A kubelet configuration file fragment looks like this:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
clusterDomain: cluster.local
clusterDNS:
- 10.96.0.10
```

## Reading the resolver configuration in a Pod

You can see what the kubelet wrote by reading `/etc/resolv.conf` from inside a Pod:

```shell
kubectl exec -it dns-example -- cat /etc/resolv.conf
```
```
search my-ns.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5
```

The `search` line lists the suffixes that the resolver appends to a name that is not fully
qualified. This is why a Pod in `my-ns` can reach `my-svc` by that short name, and can
reach a Service in another namespace with `other-svc.other-ns`.

## The ndots option

The `ndots:5` option tells the resolver that any name with fewer than five dots is first
tried with each search suffix before it is tried as an absolute name. This is convenient
for short names, but it means that a lookup for an external name such as
`example.org` may produce several failed queries before the correct one.

Two ways to reduce this extra traffic:

* End the name with a trailing dot (`example.org.`), which marks it as fully qualified.
* Lower the value in the Pod through `dnsConfig`:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: dns-example
spec:
  containers:
  - name: app
    image: busybox:1.28
    command: ["sleep", "3600"]
  dnsConfig:
    options:
    - name: ndots
      value: "2"
```

## Troubleshooting checklist

1. Run `nslookup kubernetes.default` from a Pod. If the short name fails but the fully
   qualified name works, check the search line in `/etc/resolv.conf`.
2. Compare the kubelet `clusterDomain` with the zone served by CoreDNS.
3. Check that the CoreDNS Pods are running and that the DNS Service has endpoints.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/)
* Learn how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)
