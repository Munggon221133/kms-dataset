---
title: Diagnose Pods that cannot be scheduled
content_type: task
---

A Pod can remain unscheduled when the scheduler cannot find a node that satisfies its resource requests, placement rules, or volume constraints. The Pod object exists in the API, but no node has accepted it for execution. Begin troubleshooting by reading its events and checking the scheduler's explanation before changing cluster capacity or workload settings.

## Inspect the scheduling result

In Kubernetes v1.21, a Pod that cannot be scheduled is described as `Unschedulable` rather than `Pending`. This status identifies a scheduling condition; it does not mean that the Pod container has started. A Pod may still have a Pending phase while the scheduler evaluates it, so use its conditions and events to understand the precise blocker.

```bash
kubectl get pods -n apps
kubectl describe pod web-7fddc9c8f4-abcde -n apps
kubectl get events -n apps --sort-by=.lastTimestamp
```

Look for messages such as insufficient CPU or memory, an unmatched node selector, an untolerated taint, an unavailable persistent volume, or a topology constraint that no node can satisfy. The scheduler event usually names the relevant resource or rule.

## Compare requests with node capacity

Pods request resources, and the scheduler compares those requests with each node's allocatable capacity. A node can have free memory at the operating-system level but still lack schedulable memory according to its allocatable amount. Check node status and the Pod's effective requests:

```bash
kubectl describe node worker-a
kubectl get pod web-7fddc9c8f4-abcde -n apps -o yaml
```

If requests are too large, adjust them based on measurements rather than guessing. If the workload genuinely needs the capacity, add nodes or reduce competing workloads. Account for DaemonSets and system reservations when calculating available resources.

## Check placement constraints

Review `nodeSelector`, node affinity, pod affinity and anti-affinity, topology spread constraints, and tolerations. A strict rule can leave the scheduler with no eligible node even when the cluster has spare CPU. Verify that labels on the nodes match the requested values and that taints are intentional. For storage-bound Pods, inspect PVC and PV events and confirm that the volume can bind in a compatible zone.

Do not remove constraints indiscriminately to make a Pod schedule. A placement rule may enforce security, data locality, or availability requirements. Change one constraint at a time and observe the scheduler event after each update.

## After scheduling succeeds

Once the scheduler assigns the Pod, a different class of problem may prevent it from becoming Ready: image pulls, volume mounts, container startup, or failing health checks. Use `kubectl describe pod` and container logs to follow that stage. Keep scheduling diagnosis separate from container troubleshooting so you do not mistake an image error for a capacity problem.
