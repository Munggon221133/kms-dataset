---
title: Zone-Aware Endpoint Selection
content_type: concept
weight: 55
---

<!-- overview -->

This page describes how to inspect where the endpoints of a Service run and
how to keep traffic close to its source. It focuses on practical checks and
patterns that help you confirm that nodes carry the labels your topology
settings depend on, and that endpoints are spread across failure domains.

<!-- body -->

## Why locality matters

Traffic that crosses a zone boundary usually has higher latency, and many
cloud providers charge for it. Keeping requests inside the zone of the
client reduces both. The tradeoff is resilience: if all traffic stays local
and a zone has no healthy endpoint, requests fail unless you allow a
fallback.

## Check the labels on your nodes

Topology decisions rely on labels that are present on the Node objects. The
cloud provider integration normally sets them, but clusters that run on
bare metal need an administrator to add them. List the zone and region
labels as columns:

```shell
kubectl get nodes -L topology.kubernetes.io/zone -L topology.kubernetes.io/region
```

An empty column means that the label is missing on that node. A node
without the label cannot take part in zone-based routing, and endpoints on
it are treated as having no zone.

To add a label by hand:

```shell
kubectl label node my-node topology.kubernetes.io/zone=zone-a
```

Use the same spelling and the same zone names on every node, because values
are compared as exact strings. A typing difference such as `zone-a` and
`Zone-A` creates two separate zones.

## Count endpoints per zone

Group the Pods behind a Service by node, then compare the nodes with their
zones. First list the Pods and the nodes that run them:

```shell
kubectl get pods -l app=my-app -o custom-columns=POD:.metadata.name,NODE:.spec.nodeName
```

Then look up the zone of each node using the command from the previous
section. A Service whose endpoints all sit in one zone gives no benefit from
zone-aware routing and offers no protection against the loss of that zone.

## Spread Pods across zones

Ask the scheduler to distribute replicas with a topology spread constraint
in the Pod template:

```yaml
spec:
  topologySpreadConstraints:
  - maxSkew: 1
    topologyKey: topology.kubernetes.io/zone
    whenUnsatisfiable: ScheduleAnyway
    labelSelector:
      matchLabels:
        app: my-app
```

With `maxSkew: 1`, the number of matching Pods in any zone may differ from
that in any other zone by at most one. The value `ScheduleAnyway` lets the
scheduler break the rule when no better placement is available, while
`DoNotSchedule` keeps the Pod unplaced instead.

## Read the endpoint zone information

Endpoint slices record where each endpoint lives. Inspect a slice to see
whether the data is present:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -o yaml
```

Look at the `topology` map of each endpoint. A missing map means that the
node labels were not available when the slice was written, so fix the node
labels first, and then check the slice again.

## Plan for uneven capacity

Zone-local routing assumes that each zone has a share of the endpoints that
matches its share of the clients. When one zone sends more traffic than its
endpoints can handle, those endpoints become overloaded while endpoints in
other zones sit idle. Reduce the risk in these ways:

* Run at least as many replicas as zones, and prefer a multiple of the number of zones.
* Keep the node capacity similar from one zone to another.
* Use a fallback to a wider scope, so that an unhealthy zone does not
  cause an outage.
* Watch the per-zone request rate and CPU use of your Pods.

## Summary

1. Confirm that every node has the zone and region labels.
2. Verify that endpoints are present in more than one zone.
3. Use spread constraints to keep replicas balanced.
4. Allow a fallback so that a zone without endpoints does not drop traffic.

## {{% heading "whatsnext" %}}

* Read about [Service topology](/docs/concepts/services-networking/service-topology/).
* Learn about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* See [Pod topology spread constraints](/docs/concepts/workloads/pods/pod-topology-spread-constraints/).
