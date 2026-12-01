---
title: Preparing Nodes for Resource Management
content_type: task
---

Kubernetes schedules Pods according to resource requests and available node capacity. Nodes need enough memory for the operating system, kubelet, container runtime, and workload processes. A node with little spare memory can experience eviction pressure even when the requested application containers appear to fit.

## Check node memory capacity

Each node in the cluster must have at least 2 GiB of memory for the resource-management tasks, replacing the prior minimum of at least 1 GiB of memory from Kubernetes v1.21. Treat this as a floor for the task examples, not a sizing recommendation for a production workload. Real capacity should account for system reservations and expected Pod requests.

```shell
kubectl describe node <node-name>
kubectl top nodes
```

The Node capacity and allocatable values differ because Kubernetes reserves resources for system services and eviction thresholds. Compare allocatable memory with the sum of Pod requests, and leave headroom for the kernel and processes outside containers. Metrics are sampled, so use monitoring data to understand peaks rather than relying on one `kubectl top` reading.

## Plan requests and reservations

Set memory requests on containers to help the scheduler place Pods. Requests should reflect normal needs, while limits constrain memory growth but can result in termination when exceeded. A workload with no request may be scheduled without accounting for its real consumption, increasing the chance that the node runs out of memory.

Node sizing should include kubelet and runtime overhead, DaemonSets, and expected system add-ons. A small test node may support a tutorial but not a full control plane plus application workloads. Use multiple nodes for availability and verify that each node pool meets the requirements of the Pods it will run.

## Respond to memory pressure

When memory becomes scarce, kubelet may evict Pods according to priority and quality-of-service behavior. Inspect node conditions, eviction events, and container restart counts. Reduce unnecessary memory use, adjust requests based on measured behavior, or add capacity. Do not solve persistent pressure only by raising limits; the physical node still has finite memory.

Before maintenance or upgrades, confirm that remaining nodes can absorb rescheduled workloads. Check disruption budgets and topology constraints, and avoid draining a node if the remaining cluster cannot satisfy critical requests. Record the memory assumptions used in cluster setup documentation so later operators can scale nodes before pressure becomes an outage.
Measure memory over normal and peak operation with a representative workload. Include startup spikes, caches, and sidecars in request estimates, then check OOM kills and eviction events during load tests. A node that meets the minimum may still be too small for an application with a large working set.
