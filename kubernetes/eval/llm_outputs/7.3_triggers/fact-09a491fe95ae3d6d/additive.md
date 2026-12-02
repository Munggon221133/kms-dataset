---
title: Inspecting Pod QoS Classes on a Node
content_type: task
weight: 95
---

<!-- overview -->

Kubernetes assigns every Pod a Quality of Service (QoS) class. The kubelet uses the class to
decide which Pods to protect and which to evict when a node runs short of resources. This page shows how to
find the class of a Pod, how to list Pods by class, and how the class affects node behavior.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## The three classes

* `Guaranteed`: every container has memory and CPU requests and limits, and requests are
  equal to limits. A Pod that meets this is in the `Guaranteed` QoS class.
* `Burstable`: at least one container has a request or limit, but the Pod does not meet the
  `Guaranteed` criteria.
* `BestEffort`: no container has any request or limit.

The class is derived by the API server when the Pod is created. You cannot set it directly.

## Read the class of one Pod

The class is stored in the Pod status:

```shell
kubectl get pod <pod-name> -o jsonpath='{.status.qosClass}{"\n"}'
```

The `describe` output shows the same value in the `QoS Class` line:

```shell
kubectl describe pod <pod-name> | grep "QoS Class"
```

## List all Pods with their class

To see the distribution across a namespace, print a custom column:

```shell
kubectl get pods -n <namespace> \
  -o custom-columns=NAME:.metadata.name,QOS:.status.qosClass
```

Add `--all-namespaces` to include the whole cluster. If you only need the Pods of one class,
pipe the output through `grep`:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,NAME:.metadata.name,QOS:.status.qosClass \
  | grep BestEffort
```

## Check the class on the node

The kubelet places the containers of each Pod into a cgroup directory that reflects the class. On a
node that uses the cgroupfs driver with cgroup v1, you find them under the `kubepods` hierarchy:

```shell
ls /sys/fs/cgroup/memory/kubepods/
ls /sys/fs/cgroup/memory/kubepods/burstable/
ls /sys/fs/cgroup/memory/kubepods/besteffort/
```

`Guaranteed` Pods sit directly below `kubepods`, `Burstable` Pods in the `burstable` directory and
`BestEffort` Pods in the `besteffort` directory. This layout lets the kernel apply
different limits to each class as a group.

## How the class affects the node

* **Eviction order.** Under memory or disk pressure, `BestEffort` Pods are considered first, then
  `Burstable` Pods that use more than they requested. `Guaranteed` Pods are evicted last.
* **OOM score.** The kubelet sets the `oom_score_adj` of containers by class. `Guaranteed` containers receive
  a strongly negative value, so the kernel kills them last. `BestEffort` containers receive the highest value.
* **CPU shares.** CPU requests translate to cgroup CPU shares, which decide how contended CPU time is divided.

You can read the score of a running process on the node:

```shell
cat /proc/<pid>/oom_score_adj
```

## Init containers and the class

The class of a Pod takes its init containers into account too. For `Guaranteed`, every init
container needs requests and limits for CPU and memory, in addition to the app containers.
A single init container without them moves the Pod to `Burstable`.

This catches people out when they add a small init container to a Pod that was in the
`Guaranteed` class, and then see the class change to `Burstable`.

## Troubleshooting

* **A Pod you expected to be `Guaranteed` is `Burstable`.** Check that all containers, including
  init and sidecar containers, define both CPU and memory values.
* **A LimitRange modifies the Pod.** Defaults set by a LimitRange are applied at admission and can
  change the class. Review the LimitRange objects in the namespace.
* **The class does not change after you edit a running Pod.** Resource requests of a running
  Pod cannot be edited, so create the Pod again with the intended values.

## {{% heading "whatsnext" %}}

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
* [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/)
* [Control CPU Management Policies on the Node](/docs/tasks/administer-cluster/cpu-management-policies/)
