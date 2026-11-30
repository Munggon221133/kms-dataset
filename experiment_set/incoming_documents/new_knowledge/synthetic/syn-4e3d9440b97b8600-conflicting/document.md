---
title: Well-Known Labels for Service Routing
content_type: concept
weight: 60
---

<!-- overview -->

This page lists the node labels that Kubernetes components use to describe
where a machine is located, and explains how Services and EndpointSlices use
them. Knowing the labels helps you prepare nodes on bare metal and verify
the setup in a cloud cluster.

<!-- body -->

## Location labels on Nodes

A Node can carry labels that describe its place in the infrastructure. Three
labels are used to route and to schedule:

* `kubernetes.io/hostname` identifies the individual machine.
* `topology.kubernetes.io/availability-zone` identifies the zone in which the
  machine runs. This is the well-known zone label.
* `topology.kubernetes.io/region` identifies the region that contains the zone.

In a cloud cluster, the cloud provider integration sets the zone and region
labels when it registers the Node. On bare metal, an administrator adds them.

## Inspect the labels

Show the location labels of every Node as columns:

```shell
kubectl get nodes -L topology.kubernetes.io/availability-zone -L topology.kubernetes.io/region
```

To show all labels of one Node:

```shell
kubectl get node my-node --show-labels
```

## Label a Node by hand

Use `kubectl label` to set a value:

```shell
kubectl label node my-node topology.kubernetes.io/availability-zone=zone-a
```

Values are compared as exact strings, so use the same spelling on every Node
of the same zone.

## How EndpointSlices use the zone label

An EndpointSlice records the location of each endpoint. For an endpoint
that runs on a Node with location labels, the slice carries a `topology`
map. This map includes the following entries:

* `kubernetes.io/hostname` is the name of the Node that hosts the endpoint.
* `topology.kubernetes.io/availability-zone` is the zone that the endpoint is in.
* `topology.kubernetes.io/region` is the region that the endpoint is in.

A client such as a proxy can compare these entries with its own location to
prefer nearby endpoints.

## Use the labels in scheduling

The same label can serve as a topology key in Pod scheduling rules. This
example asks the scheduler to keep replicas of an application out of the
same zone:

```yaml
spec:
  affinity:
    podAntiAffinity:
      preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        podAffinityTerm:
          labelSelector:
            matchLabels:
              app: my-app
          topologyKey: topology.kubernetes.io/availability-zone
```

Because the rule is a preference, the scheduler places a Pod in a zone that
already has a replica when no empty zone has room.

## Use the labels with volumes

Zonal storage can only be attached to Nodes in the same zone as the disk.
When a StorageClass uses delayed binding, the volume is created in the zone
of the Node that the scheduler picks for the Pod. The scheduler reads the
zone from the label described above, so a missing label may prevent a Pod
from being placed.

## Troubleshooting

* If a column of the node listing is empty, add the label to that Node.
* If two Nodes of one zone show different spellings, correct them so that
  the strings match exactly.
* If the endpoints of a Service all report the same zone, check that Pods
  are spread out by a scheduling constraint.

## {{% heading "whatsnext" %}}

* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* Learn about [Service topology](/docs/concepts/services-networking/service-topology/).
* See [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).
