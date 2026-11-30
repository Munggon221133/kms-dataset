---
title: Investigate Scheduling Delays for Pods
content_type: task
weight: 25
---

<!-- overview -->

This page shows how to investigate why a Pod takes a long time to leave
the `Pending` phase, and how to read the scheduler's own diagnostics to
find the cause. It complements the general
[Debug Pods and Replication Controllers](/docs/tasks/debug-application-cluster/debug-pod-replication-controller/)
guide with several techniques that help when the cause is not obvious from
`kubectl describe` alone.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You should have a Pod that has not started, and permission to read Events
in the namespace where the Pod lives.

<!-- steps -->

## Read the scheduling events in order

A Pod that is waiting for a node produces Events from the scheduler. List
them sorted by time so that you see the most recent decision last:

```shell
kubectl get events --field-selector involvedObject.name=my-pod --sort-by=.lastTimestamp
```

Events of type `Warning` with the reason `FailedScheduling` carry a summary
that counts the nodes rejected for each reason, for example "0/5 nodes are
available: 3 Insufficient cpu, 2 node(s) had taints that the pod didn't
tolerate". Add the numbers up: they should equal the number of nodes in the
cluster. If they do not, some nodes were filtered out before the scheduler
examined them, for example because they are not yet registered.

## Check the effective resource request

The scheduler places a Pod using the sum of the container requests, plus
any Pod overhead defined by a RuntimeClass. Init containers are handled
differently: the scheduler uses the larger of the biggest init container
request and the sum of the regular containers' requests.

To see the values the scheduler uses, print them from the Pod:

```shell
kubectl get pod my-pod -o jsonpath='{range .spec.containers[*]}{.name}{"\t"}{.resources.requests}{"\n"}{end}'
```

A LimitRange in the namespace can add default requests to containers that
do not set any. A Pod that you expected to be small can therefore request
more than you intended. Inspect the namespace to find out:

```shell
kubectl describe limitrange -n my-namespace
```

## Compare requests with allocatable capacity

Nodes advertise their schedulable capacity in `status.allocatable`, which
is lower than the total machine capacity because the kubelet reserves
resources for the system and for Kubernetes daemons. Print the allocatable
CPU and memory of every node:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,CPU:.status.allocatable.cpu,MEM:.status.allocatable.memory
```

Then look at how much is already committed on a specific node:

```shell
kubectl describe node my-node | grep -A 8 "Allocated resources"
```

If the free amount on every node is smaller than the Pod's request, the
Pod waits until capacity becomes available or a node is added.

## Look for constraints that narrow the choice of node

Several fields restrict which nodes are eligible. Review each one in the
Pod specification:

* `nodeSelector` and node affinity rules must match node labels.
* Taints on a node must be tolerated by the Pod.
* Pod anti-affinity can exclude a node that already runs a matching Pod.
* Topology spread constraints can block a node that would make the spread
  too uneven.
* A PersistentVolumeClaim bound to a zone can only be used by nodes in that zone.

You can print the labels and taints of all nodes in one command:

```shell
kubectl get nodes --show-labels
kubectl get nodes -o custom-columns=NAME:.metadata.name,TAINTS:.spec.taints
```

## Check the Pod priority

When the cluster is full, the scheduler can evict lower priority Pods to
make room for a higher priority one, but only if the Pod has a priority
class that allows it. Check the priority that was assigned:

```shell
kubectl get pod my-pod -o jsonpath='{.spec.priorityClassName}{"\t"}{.spec.priority}{"\n"}'
```

A Pod with a low priority will not preempt anything and may wait for a
long time on a busy cluster. A Pod whose preemption is under way carries
the `nominatedNodeName` field in its status, which shows the node that the
scheduler is clearing for it.

## Check that the scheduler itself is healthy

If no `FailedScheduling` event appears at all, the scheduler may not be
looking at the Pod. Confirm that the scheduler is running, and that the Pod
uses the scheduler you expect:

```shell
kubectl get pods -n kube-system -l component=kube-scheduler
kubectl get pod my-pod -o jsonpath='{.spec.schedulerName}{"\n"}'
```

If `schedulerName` refers to a custom scheduler that is not deployed, the
Pod remains unplaced because no component handles it. Either deploy that
scheduler or correct the field in the Pod template.

## Summary of a typical investigation

1. List the Events for the Pod and read the `FailedScheduling` message.
2. Compare the effective requests with the allocatable capacity of the nodes.
3. Review selectors, affinity, taints and volume zones.
4. Check the priority class and any preemption in progress.
5. Verify that the intended scheduler is running.

## {{% heading "whatsnext" %}}

* Read about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
* Learn about [taints and tolerations](/docs/concepts/scheduling-eviction/taint-and-toleration/).
* Learn about [Pod priority and preemption](/docs/concepts/configuration/pod-priority-preemption/).
