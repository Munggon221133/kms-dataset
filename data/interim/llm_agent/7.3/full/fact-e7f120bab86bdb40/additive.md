---
title: Designing Topology-Aware Traffic Routing
content_type: concept
weight: 55
---

<!-- overview -->
This page gives design guidance for keeping Service traffic close to its source.
It describes how node labels, EndpointSlices and Service routing preferences fit
together, and lists trade-offs to consider before you restrict where traffic can go.

<!-- body -->
## Why locality matters

Traffic that stays on the same node or in the same zone usually has lower latency
and, in many cloud environments, lower data transfer cost than traffic that
crosses zone or region boundaries. At the same time, strict locality can overload
a small group of Pods while others sit idle. Plan for both effects.

## Node labels that describe location

The control plane learns about the location of a node from labels. The labels
most often used are:

* `kubernetes.io/hostname` - the name of the node.
* `topology.kubernetes.io/zone` - the zone in which the node runs.
* `topology.kubernetes.io/region` - the region in which the node runs.

Cloud providers normally set the zone and region labels for you. On bare-metal
clusters, set them yourself with an automation tool so that every node carries the
same set of labels.

```shell
kubectl label node worker-1 topology.kubernetes.io/zone=rack-a
kubectl label node worker-1 topology.kubernetes.io/region=dc-east
```

Check for gaps by listing the nodes with their labels as columns:

```shell
kubectl get nodes -L topology.kubernetes.io/zone -L topology.kubernetes.io/region
```

A node that has an empty value in either column will not match a topology
preference that refers to that label.

## Checking the data that drives routing

EndpointSlices carry topology information for each endpoint. Inspect a slice to
confirm that the zone of each endpoint is what you expect:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -o yaml
```

When endpoints are missing a zone, the cause is often a Pod that is scheduled on
a node without the zone label. Fix the node label first, and then look at the
Service.

## Choosing a preference order

Order your preferences from the most specific location to the least specific.
The following order is common:

1. The same node.
2. The same zone.
3. The same region.
4. Any endpoint in the cluster.

Each step you add makes the Service more available but also reduces locality.
End the list with a catch-all entry when losing connectivity is worse than
crossing a boundary. Leave the catch-all out when you need to guarantee that
traffic never leaves a region, for instance because of data residency rules.

## Capacity planning

Locality-based routing sends each client to the endpoints nearest to it. This only
works well when endpoints are spread in proportion to client load. Consider these
points:

* Spread replicas across zones with Pod topology spread constraints so that each
  zone has enough capacity for its own clients.
* Size each zone so that it can absorb part of the load of a zone that loses
  endpoints, if your preference list allows spill-over.
* Avoid very small replica counts. With two replicas in three zones, one zone
  always has no local endpoint.

## Testing your configuration

Before relying on a routing preference in production, verify it:

1. Run a client Pod in each zone.
2. Send repeated requests to the Service and record which endpoint answers.
3. Delete the local endpoints of one zone and confirm that the traffic either
   falls back as you planned or fails, depending on what you want.

Record the result in your runbook so that operators understand the behavior in
an outage.

## Caveats

* A Service that depends on locality is harder to reason about when you debug it,
  because two clients in different places can see different answers from the same
  Service name.
* Locality preferences do not change DNS records. Clients still resolve the same
  cluster IP.
* Labels are free-form strings. A typo in a label value creates an additional,
  separate zone or region that no other node shares.

## {{% heading "whatsnext" %}}

* Read about [Service topology](/docs/concepts/services-networking/service-topology/).
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* See [Pod topology spread constraints](/docs/concepts/workloads/pods/pod-topology-spread-constraints/).
