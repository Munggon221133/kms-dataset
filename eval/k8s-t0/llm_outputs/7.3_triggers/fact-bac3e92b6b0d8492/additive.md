---
title: Inspecting and Tuning Cluster DNS
content_type: task
weight: 60
---

<!-- overview -->
This page shows how to find out which DNS add-on runs in a cluster, how to read its configuration, and how to check that Pods resolve names as you expect. The steps apply to clusters created with kubeadm.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a kubeadm cluster and permission to read objects in the `kube-system` namespace.

<!-- steps -->

## Find the DNS add-on

Both of the DNS add-ons that kubeadm can install keep the label `k8s-app=kube-dns` on their Pods and on their Service. This means that the label does not tell you which add-on you run. To find out, look at the image of the containers:

```shell
kubectl -n kube-system get deployment -l k8s-app=kube-dns \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.template.spec.containers[*].image}{"\n"}{end}'
```

An image whose name contains `coredns` identifies CoreDNS. An image with `kube-dns` or `dnsmasq` in the name identifies kube-dns.

The Service that Pods use to reach DNS is named `kube-dns` in both cases, and its cluster IP is the address that the kubelet writes to `/etc/resolv.conf` inside every Pod. You can check it with:

```shell
kubectl -n kube-system get service kube-dns
```

## Read the CoreDNS configuration

CoreDNS reads its configuration from a ConfigMap named `coredns`:

```shell
kubectl -n kube-system get configmap coredns -o yaml
```

The `Corefile` key contains one server block. Each line inside the block enables a plugin. The ones that matter most when you debug are:

* `kubernetes` answers names inside the cluster domain, usually `cluster.local`.
* `forward` sends other queries to an upstream resolver. By default, it uses the resolvers listed in `/etc/resolv.conf` of the node.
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

Replace `192.0.2.53` with the address of your resolver. Save the ConfigMap. CoreDNS reloads its configuration without a restart, and you can check the logs to confirm:

```shell
kubectl -n kube-system logs -l k8s-app=kube-dns --tail=20
```

## Test name resolution

Start a short-lived Pod with DNS tools and run a few queries:

```shell
kubectl run dns-test --image=busybox:1.28 --restart=Never --rm -it -- nslookup kubernetes.default
```

The answer should list the cluster IP of the `kubernetes` Service. To test an internal name from the stub domain, replace the query with a host in that domain.

If the lookup fails, check these items in order:

1. The DNS Pods are running and ready.
2. The `kube-dns` Service has endpoints.
3. The Pod can reach the cluster IP of the Service on port 53.
4. The `Corefile` has no syntax error. A syntax error appears in the logs of the DNS Pods.

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns
kubectl -n kube-system get endpoints kube-dns
```

## Change the number of replicas

kubeadm starts two replicas of the DNS Deployment. For a larger cluster, you can raise the count to spread the query load:

```shell
kubectl -n kube-system scale deployment coredns --replicas=3
```

Scaling a Deployment by hand is overwritten when you run `kubeadm upgrade`, so record the value that you want in your own configuration management.

## Clean up

If you created a test Pod and it was not removed, delete it:

```shell
kubectl delete pod dns-test
```

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).
