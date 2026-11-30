---
title: Scaling Replicated Workloads
content_type: concept
weight: 35
---

<!-- overview -->
Several workload resources keep a desired number of Pod replicas running: ReplicaSets, ReplicationControllers, Deployments and StatefulSets. This page collects practical guidance on how the replica count is set, changed and observed, and on a few situations that often surprise people.

<!-- body -->
## Where the replica count lives

For these resources, the number of Pods to maintain is stored in `.spec.replicas`. The controller compares that number with the Pods it can find through its selector, and creates or deletes Pods to close the gap. If you do not specify `.spec.replicas`, then it defaults to 1.

The current state is reported separately in the `.status` section. Three fields are useful when you investigate scaling:

- `.status.replicas` is the number of Pods the controller has created.
- `.status.readyReplicas` is the number of those Pods that pass their readiness checks.
- `.status.availableReplicas` is the number of Pods that have been ready for the minimum time you configured (available for Deployments and ReplicaSets).

A difference between `.spec.replicas` and `.status.readyReplicas` for a long period usually points to a scheduling problem, an image that cannot be pulled, or a failing readiness probe.

## Changing the replica count

There are three common ways to change `.spec.replicas`.

### Using kubectl scale

```shell
kubectl scale deployment/frontend --replicas=5
```

You can make the command conditional, so that it only applies when the current count matches what you expect:

```shell
kubectl scale deployment/frontend --current-replicas=3 --replicas=5
```

If the current count is different, the command fails and nothing is changed. This is helpful in scripts that might run at the same time as another operator.

### Editing the manifest

Edit the `replicas` field in the manifest stored in version control and apply it again:

```shell
kubectl apply -f frontend.yaml
```

This keeps the file as the single source of truth and is the approach that fits a GitOps workflow.

### Using the scale subresource

Workload resources that support scaling expose a `scale` subresource. Tools such as the HorizontalPodAutoscaler use it, so they do not need to know the shape of each individual resource:

```shell
kubectl get --raw /apis/apps/v1/namespaces/default/deployments/frontend/scale
```

## Interaction with autoscaling

When a HorizontalPodAutoscaler targets a workload, the autoscaler owns the replica count. If your manifest also contains a fixed `replicas` value, every `kubectl apply` resets the count to that value, and the autoscaler then has to correct it again. To avoid this churn, remove the `replicas` field from the manifest once an autoscaler manages the workload.

## Scaling to zero

Setting `.spec.replicas` to 0 is valid. The controller deletes all of its Pods, but the object itself remains, along with its selector and Pod template. This is a convenient way to pause a workload while keeping its configuration. To resume, set the replica count to a positive number.

Scaling to zero does not remove Services or PersistentVolumeClaims that belong to the application. Storage created through a StatefulSet's volume claim templates is kept as well, so the data is still present when you scale back up.

## Scaling down: which Pods are removed

When the controller must delete Pods, it does not choose at random. For ReplicaSets, the controller prefers to remove Pods in this order:

1. Pods that are not yet scheduled to a node.
2. Pods that are not ready, over Pods that are ready.
3. Pods that have been ready for a shorter time.
4. Pods with a higher number of container restarts.
5. Pods that were created more recently.

You can influence the choice by setting the `controller.kubernetes.io/pod-deletion-cost` annotation on a Pod. Pods with a lower cost are removed first.

## Keeping capacity during disruptions

A larger replica count does not by itself protect an application from voluntary disruptions such as node drains. Combine replicas with a PodDisruptionBudget, and spread Pods across failure domains using topology spread constraints or anti-affinity rules. A workload with three replicas that all land on the same node is still one failure away from an outage.

## Troubleshooting checklist

- Compare `.spec.replicas` with `.status.readyReplicas` using `kubectl get`.
- Run `kubectl describe` on the controller and read the events at the bottom of the output.
- Confirm that the selector matches the labels in the Pod template.
- Check for ResourceQuota limits in the namespace that stop Pod creation.
- Check whether a HorizontalPodAutoscaler is overriding your manual changes.

## {{% heading "whatsnext" %}}

* Learn about [ReplicaSets](/docs/concepts/workloads/controllers/replicaset/).
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/).
* Learn about [Horizontal Pod Autoscaling](/docs/tasks/run-application/horizontal-pod-autoscale/).
