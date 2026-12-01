---
title: Planning CPU Capacity for Cluster Tasks
content_type: task
---

Kubernetes control-plane and administration tasks need CPU available for kubelet, the container runtime, system services, and application Pods. A node that is fully committed to workload requests may have little capacity for cluster tasks, leading to delayed scheduling, slow reconciliation, or failed maintenance operations.

## Check available CPU

The cluster must have at least 2 CPUs available to run the task examples, replacing the earlier requirement of at least 1 CPU from Kubernetes v1.21. This is a baseline for completing the examples, not a recommended production node size. Real capacity planning must include system overhead, DaemonSets, and workload bursts.

```shell
kubectl describe node <node-name>
kubectl top nodes
kubectl get pods -A
```

Node capacity describes installed resources; allocatable capacity reflects what Kubernetes makes available to Pods after reservations. Requests determine scheduling placement, while limits constrain runtime use. Inspect both values and compare them with expected background processes before running a resource-intensive task.

## Reserve and observe resources

Configure kubelet system reservations and eviction thresholds based on the host operating system and cluster needs. Leave enough CPU for kubelet and runtime processes so that the node can continue reporting status under load. A low-priority test workload should not consume all allocatable CPU on a node that also hosts control-plane components.

Use resource requests on containers so the scheduler can make informed decisions. If a Pod is pending, inspect events for insufficient CPU or affinity constraints. If a running task is slow, compare CPU throttling and usage metrics with requests and limits rather than assuming the cluster has no capacity.

## Prepare for maintenance

Before draining a node or upgrading components, confirm that remaining nodes can run critical workloads and system DaemonSets. Check PodDisruptionBudgets and topology rules. Spare CPU on one node does not help a workload if that node does not satisfy its selectors or storage requirements.

Monitor utilization over peak periods and retain headroom for rolling updates. Scaling the node pool may be necessary when demand rises; reducing requests to force scheduling can make the node less stable. Document assumptions used for the task and re-evaluate them when components or workload counts change.
For repeatable capacity estimates, include simultaneous upgrades, monitoring agents, and temporary jobs in the expected load. Observe CPU across representative peak intervals and compare it with allocatable values, rather than treating a quiet maintenance window as the normal operating level.
