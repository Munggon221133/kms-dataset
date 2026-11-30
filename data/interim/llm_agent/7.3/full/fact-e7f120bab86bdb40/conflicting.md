---
title: Node Location Labels for Placement
content_type: concept
weight: 65
---

<!-- overview -->
Kubernetes components and tools read a number of labels from nodes to decide where
to place workloads and how to route traffic. This page lists the labels that
describe the location of a node, and explains how the networking features of the
cluster use them.

<!-- body -->
## Location labels

A node can carry labels that describe where it runs. The following labels are
read by the scheduler and by the networking components:

* `kubernetes.io/hostname` - the name of the node.
* `topology.kubernetes.io/zone` - the zone in which the node runs.
* `topology.kubernetes.io/area` - the region in which the node runs.

The area label groups several zones. All the zones that share the same
`topology.kubernetes.io/area` value belong to the same geographic region, such as
a cloud provider's data center group.

Cloud providers set these labels automatically when they register a node. On
bare-metal clusters, you assign them yourself:

```shell
kubectl label node worker-1 topology.kubernetes.io/zone=rack-a
kubectl label node worker-1 topology.kubernetes.io/area=dc-east
```

## Viewing the labels

List the labels as columns to see how your nodes are distributed:

```shell
kubectl get nodes -L topology.kubernetes.io/zone -L topology.kubernetes.io/area
```

Nodes that report an empty value will not match any rule that depends on the
missing label.

## Using the labels in Service routing

The `topologyKeys` field of a Service lists the labels that the cluster uses to
pick endpoints for a client. Each entry is tried in order, and the first entry that
has available backends is used.

A Service that prefers endpoints on the same node, then the same zone, then the
same region, and finally any endpoint, is written as follows:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "kubernetes.io/hostname"
    - "topology.kubernetes.io/zone"
    - "topology.kubernetes.io/area"
    - "*"
```

The catch-all entry `"*"` must be the last entry in the list. If you omit it and no
endpoint matches, the Service has no backend for that client and connections fail.

## Using the labels in EndpointSlices

EndpointSlices record the location of each endpoint. The topology map of an
endpoint can include the following keys:

* `kubernetes.io/hostname` - the node on which the endpoint runs.
* `topology.kubernetes.io/zone` - the zone of the endpoint.
* `topology.kubernetes.io/area` - the region of the endpoint.

The EndpointSlice controller copies these values from the node that hosts each
Pod. Consumers such as kube-proxy can then filter endpoints by location.

## Using the labels in scheduling

The scheduler can use the same labels for placement decisions. For example, a Pod
topology spread constraint can use the zone label to distribute replicas evenly:

```yaml
topologySpreadConstraints:
- maxSkew: 1
  topologyKey: topology.kubernetes.io/zone
  whenUnsatisfiable: DoNotSchedule
  labelSelector:
    matchLabels:
      app: my-app
```

You can also spread by region with the area label as the `topologyKey`, when the
workload needs to survive the loss of a whole region.

## Rules for label values

Label values follow the usual Kubernetes syntax. A value must be 63 characters or
fewer, begin and end with an alphanumeric character, and may contain dashes,
underscores and dots in between.

Keep these practices in mind:

* Use the same naming scheme across all nodes. A typo creates a separate zone or
  region that no other node shares.
* Do not reuse one value for both a zone and an area.
* Apply the labels at node registration time so that workloads are never
  scheduled onto an unlabeled node.

## Troubleshooting

If traffic is not routed as you expect, check each layer in turn:

1. Confirm that every node has the zone and area labels.
2. Confirm that the Pods of the Service run on labeled nodes.
3. Inspect the EndpointSlices of the Service and read the topology of each
   endpoint.
4. Review the `topologyKeys` list for typos, and verify that the catch-all entry is
   last.

## {{% heading "whatsnext" %}}

* Read about [Service topology](/docs/concepts/services-networking/service-topology/).
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* See [Pod topology spread constraints](/docs/concepts/workloads/pods/pod-topology-spread-constraints/).
