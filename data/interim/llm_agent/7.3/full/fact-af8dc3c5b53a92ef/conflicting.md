---
title: Inspecting and Tuning Cluster DNS
content_type: task
weight: 31
---

<!-- overview -->

This page shows how to find the DNS add-on in a cluster, inspect its configuration and
adjust how it forwards queries for names outside the cluster.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read and edit ConfigMaps in the `kube-system` namespace.

## Find the DNS Service

The DNS add-on is exposed through a Service in the `kube-system` namespace. The Service is
named `coredns`, whether the Pods behind it run CoreDNS or another provider:

```shell
kubectl get svc --namespace=kube-system coredns
```
```
NAME      TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)                  AGE
coredns   ClusterIP   10.96.0.10   <none>        53/UDP,53/TCP,9153/TCP   3d
```

The `CLUSTER-IP` is the address that kubelets place in the `nameserver` line of each Pod's
`/etc/resolv.conf`.

List the Pods that serve it:

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
```

## Inspect the configuration

The DNS Pods read their configuration from a ConfigMap named `coredns`. Print it:

```shell
kubectl get configmap coredns --namespace=kube-system -o yaml
```

The `Corefile` key holds the server configuration:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        errors
        health
        kubernetes cluster.local in-addr.arpa ip6.arpa {
           pods insecure
           fallthrough in-addr.arpa ip6.arpa
        }
        forward . /etc/resolv.conf
        cache 30
        loop
        reload
    }
```

## Forward a domain to a private resolver

To send queries for an internal company domain to a specific resolver, add a server block
to the Corefile:

```yaml
data:
  Corefile: |
    .:53 {
        errors
        kubernetes cluster.local in-addr.arpa ip6.arpa {
           pods insecure
           fallthrough in-addr.arpa ip6.arpa
        }
        forward . /etc/resolv.conf
        cache 30
    }
    example.org:53 {
        errors
        cache 30
        forward . 192.0.2.53
    }
```

Edit the ConfigMap with:

```shell
kubectl edit configmap coredns --namespace=kube-system
```

The `reload` plugin picks up the edit after a short delay, so the DNS Pods do not have to be
restarted.

## Verify the result

Resolve a name from the private domain in a throwaway Pod:

```shell
kubectl run -it --rm dns-probe --image=busybox:1.28 --restart=Never -- \
  nslookup host1.example.org
```

The answer should come from the resolver you configured. Check the DNS Pod logs if it
does not:

```shell
kubectl logs --namespace=kube-system -l k8s-app=kube-dns --tail=50
```

## Scaling the DNS Pods

Large clusters often need more than the default two replicas. Scale the Deployment to match
the query load:

```shell
kubectl scale deployment coredns --namespace=kube-system --replicas=4
```

Alternatively, run a horizontal autoscaler that sizes the Deployment according to the number
of nodes and cores in the cluster.

## {{% heading "whatsnext" %}}

* Learn how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/)
