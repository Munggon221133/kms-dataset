---
title: Plan Service Address Ranges for a Dual-Stack Cluster
content_type: task
weight: 75
---

<!-- overview -->
This page describes how to plan the address ranges that are used for Services
in a cluster that supports both IPv4 and IPv6, and which settings of the
control plane take part in the allocation.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

* A cluster that is prepared for IPv4/IPv6 dual-stack networking.
* Access to the control plane nodes.

<!-- steps -->

## How Services receive addresses

Each Service of type ClusterIP, NodePort or LoadBalancer receives one or more
cluster IP addresses. The addresses are taken from ranges that the
administrator defines for the control plane. A Service that does not say which
family it wants receives an address from the default family.

## Choose the default family

The address family of a Service defaults to the address family of the first
range that is configured via the `--service-cidr-ranges` flag on the
kube-controller-manager. Place the range of the family that most of your
workloads use at the start of the list.

For a cluster where IPv4 is the main family:

```shell
kube-controller-manager --service-cidr-ranges=10.96.0.0/16,fd00:10:96::/112
```

For a cluster where IPv6 is the main family, swap the order of the two
entries.

## Size the ranges

Pick a range that is large enough for the number of Services that you expect,
with room for growth. As a guide:

| Prefix        | Approximate number of addresses |
|---------------|---------------------------------|
| `/24` (IPv4)  | 250                             |
| `/20` (IPv4)  | 4,000                           |
| `/16` (IPv4)  | 65,000                          |
| `/112` (IPv6) | 65,000                          |

Ranges for Services must not overlap with the Pod network or with the node
network. Overlaps lead to routing errors that are hard to diagnose.

## Configure the API server

The API server needs the same list of ranges as the controller manager. Keep
the order identical in both places. A mismatch can cause an address to be
accepted by one component and rejected by the other.

```shell
kube-apiserver --service-cidr-ranges=10.96.0.0/16,fd00:10:96::/112
```

{{< note >}}
Keep a record of the values you use for both components, so that the
configuration of the control plane can be reviewed in a single place.
{{< /note >}}

## Verify the allocation

Create a Service without any family settings and look at the result:

```shell
kubectl create service clusterip demo --tcp=80:80
kubectl get service demo -o jsonpath='{.spec.ipFamilyPolicy}{"\n"}{.spec.clusterIPs}{"\n"}'
```

The address printed in `.spec.clusterIPs` belongs to the first range in the
list. Delete the test Service when you are done:

```shell
kubectl delete service demo
```

## Request a specific family

A Service can ask for a particular family with `.spec.ipFamilies`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: demo-ipv6
spec:
  ipFamilyPolicy: SingleStack
  ipFamilies:
  - IPv6
  selector:
    app: demo
  ports:
  - port: 80
```

The Service receives an address from the IPv6 range even when IPv4 is the
default family.

## Plan for several clusters

If you operate several clusters, use the same ordering of families in all of
them. Workloads that rely on the default family then behave the same everywhere,
and manifests can be shared without edits.

## {{% heading "whatsnext" %}}

* Read [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Read [Validate IPv4/IPv6 dual-stack](/docs/tasks/network/validate-dual-stack/)
* Read [Services](/docs/concepts/services-networking/service/)
