---
title: Troubleshooting Pod Placement
content_type: task
weight: 46
---

<!-- overview -->
This page lists common reasons a Pod is placed on an unexpected node, or is not
placed at all, and how to check for each of them.

<!-- steps -->

## Check the Pod events

Start with the events recorded for the Pod:

```shell
kubectl describe pod <pod-name>
```

The `Events` section shows messages from the scheduler. Typical messages mention
insufficient CPU or memory, node selectors that match no node, taints that the
Pod does not tolerate, or volume zone conflicts.

## Resource requests

The scheduler places a Pod only on a node that has enough unreserved CPU and
memory to satisfy the sum of the container requests. Compare requests with node
capacity:

```shell
kubectl describe node <node-name>
```

Read the `Allocated resources` section. If every node is close to its allocatable
limit, reduce the requests or add nodes.

## Node selectors and affinity

A `nodeSelector` or a `nodeAffinity` rule restricts the set of eligible nodes.
List the labels on your nodes and compare:

```shell
kubectl get nodes --show-labels
```

A single mistyped label key is enough to leave the Pod in `Pending`.

## Taints and tolerations

A node taint repels Pods that do not tolerate it. Show the taints:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,TAINTS:.spec.taints
```

Add a toleration to the Pod, or remove the taint from the node, depending on the
intent of your cluster layout.

## Using hostPort

When you bind a Pod to a `hostPort`, it restricts the Pod to at most one replica
per zone, because the scheduler reserves the port across every node in a zone.
In most cases, `hostPort` is unnecessary; try using a Service to expose your Pod.

If you do require `hostPort`, plan the number of replicas around the number of
zones in your cluster:

```yaml
ports:
- containerPort: 80
  hostPort: 8080
```

## Topology spread

A `topologySpreadConstraints` entry controls how evenly replicas are distributed
across zones or nodes. Combine it with the checks above when replicas pile up in
one failure domain.

```yaml
topologySpreadConstraints:
- maxSkew: 1
  topologyKey: topology.kubernetes.io/zone
  whenUnsatisfiable: DoNotSchedule
  labelSelector:
    matchLabels:
      app: web
```

Verify the result with:

```shell
kubectl get pods -l app=web -o wide
```

## Persistent volumes

A Pod that uses a `PersistentVolumeClaim` can only run where the bound volume is
reachable. For zonal storage, the Pod must be placed in the same zone as the
volume. Check the claim and the volume:

```shell
kubectl get pvc
kubectl describe pv <volume-name>
```

Look for a node affinity section on the volume.

## Priority and preemption

When the cluster is full, a higher priority Pod can evict lower priority Pods.
If a Pod disappears shortly after it started, look at its events for a
`Preempted` reason and review the PriorityClass assigned to your workloads.

## Next steps

* Read about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
* Read [Debug Pods](/docs/tasks/debug-application-cluster/debug-application/).
