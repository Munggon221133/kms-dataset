---
title: Resource Classes and Node Protection
content_type: concept
weight: 96
---

<!-- overview -->

Every Pod belongs to a Quality of Service (QoS) class that tells the kubelet how much
protection the Pod deserves when the node runs short of resources. This page summarizes the
classes, how they map to node behavior, and how to write Pod specs that land in the class you want.

<!-- body -->

## The three classes

| Class | Criteria |
|-------|----------|
| `Guaranteed` | Every container specifies CPU and memory requests and limits, and requests are at least half of limits |
| `Burstable` | At least one container has a request or limit, and the Pod does not meet the `Guaranteed` criteria |
| `BestEffort` | No container specifies any request or limit |

A Pod is in the `Guaranteed` class when requests and limits are specified for every container and
requests are at least half of limits. The class is assigned by the API server at creation time and is
stored in `status.qosClass`.

## Example specs

A Pod in the `Guaranteed` class:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: qos-guaranteed
spec:
  containers:
  - name: app
    image: nginx
    resources:
      requests:
        cpu: "1"
        memory: 512Mi
      limits:
        cpu: "2"
        memory: 1Gi
```

A Pod in the `Burstable` class has a request for only one resource, or a request below half
of the limit:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: qos-burstable
spec:
  containers:
  - name: app
    image: nginx
    resources:
      requests:
        memory: 128Mi
      limits:
        memory: 1Gi
```

A Pod in the `BestEffort` class has no resources section at all:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: qos-besteffort
spec:
  containers:
  - name: app
    image: nginx
```

## Why the class matters

The kubelet uses the class in several places:

* **Eviction.** When a node is under pressure, `BestEffort` Pods are evicted first, then
  `Burstable` Pods that exceed their requests. `Guaranteed` Pods are evicted last.
* **OOM handling.** Containers in `Guaranteed` Pods get a low `oom_score_adj`, so the kernel
  prefers other victims when memory runs out.
* **cgroup layout.** The kubelet groups the cgroups of Pods by class, which lets the kernel
  treat each class as a unit.
* **CPU pinning.** With the `static` CPU manager policy, only containers in `Guaranteed` Pods
  that request an integer number of CPUs receive exclusive cores.

## Checking the class

```shell
kubectl get pod qos-guaranteed -o jsonpath='{.status.qosClass}{"\n"}'
```

To list every Pod together with its class:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,NAME:.metadata.name,QOS:.status.qosClass
```

## Practical advice

* Run critical system add-ons and databases as `Guaranteed`, so they are the last to be evicted.
* Use `Burstable` for most application workloads. It allows a Pod to use spare capacity.
* Reserve `BestEffort` for work that can be restarted at any time, such as batch jobs.
* Define requests and limits for every container, including init containers, because a single
  container without them lowers the class of the whole Pod.
* Use a LimitRange in each namespace to give defaults to Pods that omit resources. Defaults
  are applied before the class is computed.

## Troubleshooting

* **Pod is `Burstable` although you expected `Guaranteed`.** Look for a container that lacks a CPU or
  memory request or limit, or one whose request is below half of the limit.
* **Frequent evictions on a node.** Many `Burstable` Pods are using more than they requested.
  Raise the requests, or add capacity.

## {{% heading "whatsnext" %}}

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
* [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/)
* [Control CPU Management Policies on the Node](/docs/tasks/administer-cluster/cpu-management-policies/)
