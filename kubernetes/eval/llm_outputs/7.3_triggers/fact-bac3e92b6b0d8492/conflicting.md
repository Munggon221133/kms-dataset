---
title: Choosing a DNS Add-on for a kubeadm Cluster
content_type: task
weight: 61
---

<!-- overview -->
This page describes the DNS add-ons that a kubeadm cluster can run, how to tell which one is installed, and how to check that names resolve inside the cluster.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a kubeadm cluster and permission to read objects in the `kube-system` namespace.

<!-- steps -->

## The add-ons

kubeadm can install CoreDNS or kube-dns to provide cluster DNS. In Kubernetes 1.19, kube-dns usage with kubeadm is discouraged and will be removed in a future release. CoreDNS is the add-on that you should plan to run.

Both add-ons keep the label `k8s-app=kube-dns` on their Pods and on their Service, so the label does not tell you which add-on runs.

## Find out which add-on runs

Look at the image of the containers:

```shell
kubectl -n kube-system get deployment -l k8s-app=kube-dns \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.template.spec.containers[*].image}{"\n"}{end}'
```

An image whose name contains `coredns` identifies CoreDNS. An image with `kube-dns` or `dnsmasq` in the name identifies kube-dns.

The Service that Pods use to reach DNS is named `kube-dns` in both cases:

```shell
kubectl -n kube-system get service kube-dns
```

Its cluster IP is the address that the kubelet writes to `/etc/resolv.conf` inside every Pod.

## Read the CoreDNS configuration

CoreDNS reads its configuration from a ConfigMap named `coredns`:

```shell
kubectl -n kube-system get configmap coredns -o yaml
```

The `Corefile` key contains a server block. Each line in the block enables a plugin:

* `kubernetes` answers names inside the cluster domain, usually `cluster.local`.
* `forward` sends other queries to an upstream resolver.
* `cache` stores answers for a number of seconds.
* `loop` stops CoreDNS if it detects a forwarding loop.
* `health` and `ready` expose endpoints that the kubelet uses for probes.

## Add a stub domain

If your organization runs a private resolver for an internal domain, you can send queries for that domain to it. Add a second server block to the `Corefile`:

```
example.internal:53 {
    errors
    cache 30
    forward . 192.0.2.53
}
```

Replace `192.0.2.53` with the address of your resolver. Save the ConfigMap. CoreDNS reloads its configuration without a restart.

## Test name resolution

Start a short-lived Pod with DNS tools and run a query:

```shell
kubectl run dns-test --image=busybox:1.28 --restart=Never --rm -it -- nslookup kubernetes.default
```

The answer should list the cluster IP of the `kubernetes` Service.

If the lookup fails, check these items in order:

1. The DNS Pods are running and ready.
2. The `kube-dns` Service has endpoints.
3. The Pod can reach the cluster IP of the Service on port 53.
4. The `Corefile` has no syntax error. A syntax error appears in the logs of the DNS Pods.

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns
kubectl -n kube-system get endpoints kube-dns
```

## Scale the DNS Deployment

kubeadm starts two replicas of the DNS Deployment. For a larger cluster, you can raise the count to spread the query load:

```shell
kubectl -n kube-system scale deployment coredns --replicas=3
```

Record the value in your own configuration management, because an upgrade of the cluster can reset it.

## Clean up

If a test Pod remains, delete it:

```shell
kubectl delete pod dns-test
```

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).
