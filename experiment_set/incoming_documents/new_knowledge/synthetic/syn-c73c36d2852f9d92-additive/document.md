---
title: Debugging DNS Resolution Inside Pods
content_type: task
weight: 125
---

<!-- overview -->

This task shows how to check that DNS names resolve correctly from inside a Pod,
and how to read the information the cluster DNS add-on provides to every container.
It complements [Configure DNS for a Cluster](/docs/tasks/access-application-cluster/configure-dns-cluster/).

In Kubernetes version 1.11 and later CoreDNS is the default DNS server, so the examples
below assume a CoreDNS Deployment in the `kube-system` namespace. The same checks
work with other DNS add-ons, but the Pod labels and log format can differ.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a cluster with a working network plugin and a DNS add-on.

<!-- steps -->

## Create a Pod for testing

Create a small Pod that has DNS lookup tools installed:

```shell
kubectl run dnsutils --image=k8s.gcr.io/e2e-test-images/jessie-dnsutils:1.3 --restart=Never --command -- sleep 3600
```

Wait until the Pod is running:

```shell
kubectl get pod dnsutils
```

## Inspect the resolver configuration

Every Pod gets a `/etc/resolv.conf` file written by the kubelet. Print it:

```shell
kubectl exec dnsutils -- cat /etc/resolv.conf
```

The output is similar to this:

```
search default.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5
```

Three details matter when you troubleshoot:

* The `nameserver` address is the ClusterIP of the `kube-dns` Service. The Service keeps
  this name even when the Pods behind it run CoreDNS.
* The `search` list contains the Pod's own namespace first. A short name such as `my-service`
  is therefore tried as `my-service.default.svc.cluster.local` before anything else.
* `ndots:5` means that a name with fewer than five dots is tried against every search
  domain before it is tried as an absolute name.

## Resolve a Service name

Create a Service and look it up by its short name and by its fully qualified name:

```shell
kubectl create deployment web --image=nginx
kubectl expose deployment web --port=80
kubectl exec dnsutils -- nslookup web
kubectl exec dnsutils -- nslookup web.default.svc.cluster.local
```

Both lookups return the same ClusterIP. If only the fully qualified name works, check that
the Pod's `search` list contains the namespace of the Service.

## Reduce unnecessary lookups

Because of `ndots:5`, an external name such as `example.org` generates several failed
queries before the final successful one. Two techniques reduce this load:

1. End the name with a trailing dot, for example `example.org.`, so that it is treated as absolute.
2. Lower the `ndots` value for a workload with the `dnsConfig` field of the Pod spec:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: low-ndots
spec:
  containers:
  - name: app
    image: nginx
  dnsConfig:
    options:
    - name: ndots
      value: "2"
```

Lowering `ndots` is a trade-off. Short names that rely on the search list, such as
`web.default`, might stop resolving, so test the application after the change.

## Check the DNS Pods

If lookups fail, confirm that the DNS Pods are healthy:

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
kubectl logs --namespace=kube-system -l k8s-app=kube-dns --tail=20
```

The `k8s-app=kube-dns` label is kept on the CoreDNS Pods so that existing tooling, such as
monitoring rules and Service selectors, continues to work. Look for log lines that report
upstream timeouts or a forwarding loop. A loop usually means that the node's own
`/etc/resolv.conf` points at a local stub resolver; point the kubelet at a different
resolver file with the `--resolv-conf` flag to correct it.

## Clean up

```shell
kubectl delete pod dnsutils
kubectl delete service web
kubectl delete deployment web
```

## {{% heading "whatsnext" %}}

* Read [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
