---
title: Checking the Health of Cluster DNS
content_type: task
weight: 30
---

<!-- overview -->

This page shows how to confirm that the DNS add-on in your cluster is running, reachable and
wired up to the kubelet. It is a good first stop when Pods cannot resolve names.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read objects in the `kube-system` namespace.

## Locate the DNS Pods and Service

The DNS Pods carry the label `k8s-app=kube-dns`, whichever DNS provider runs behind them:

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
```
```
NAME                       READY   STATUS    RESTARTS   AGE
coredns-74ff55c5b-4xk7d    1/1     Running   0          3d
coredns-74ff55c5b-q9mzp    1/1     Running   0          3d
```

The Service in front of them is named `kube-dns`:

```shell
kubectl get svc --namespace=kube-system kube-dns
```
```
NAME       TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)                  AGE
kube-dns   ClusterIP   10.96.0.10   <none>        53/UDP,53/TCP,9153/TCP   3d
```

Port 9153 is the metrics port. Port 53 is served over both UDP and TCP.

## Check that the Service has endpoints

A Service with no endpoints cannot answer queries. List the endpoints:

```shell
kubectl get endpoints kube-dns --namespace=kube-system
```

You should see one address and port pair for each running DNS Pod. If the list is empty,
check that the Pods are `Ready`, and that their labels match the Service selector.

## Compare the cluster IP with the kubelet setting

Each kubelet writes the address of the DNS Service into the `/etc/resolv.conf` of the Pods it
starts. That address comes from the kubelet's `clusterDNS` setting, and it has to equal the
cluster IP of the DNS Service.

Read the address in a Pod:

```shell
kubectl exec -it dns-example -- cat /etc/resolv.conf
```

The `nameserver` line should show the same IP as the `CLUSTER-IP` column above. If it does
not, the kubelet configuration on that node is out of step with the cluster.

## Run a query

Start a Pod from a small image and resolve a name that always exists:

```shell
kubectl run -it --rm dns-probe --image=busybox:1.28 --restart=Never -- \
  nslookup kubernetes.default
```

A healthy cluster answers with the cluster IP of the `kubernetes` Service. If the
answer takes several seconds, look at the DNS Pod logs for timeouts to the upstream
resolver.

## Read the DNS Pod logs

```shell
kubectl logs --namespace=kube-system -l k8s-app=kube-dns --tail=50
```

Typical problems that show up here are loops detected in the forwarding configuration, and
failures to reach the upstream servers listed in `/etc/resolv.conf` on the node.

## Look at the metrics

The metrics port exposes counters such as the number of queries served and the number of
responses by result code. A steady rise in `SERVFAIL` responses suggests a problem with the
upstream servers rather than with the cluster.

## {{% heading "whatsnext" %}}

* Learn how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/)
