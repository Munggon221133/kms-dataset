---
title: Replica Counts for Workload Resources
content_type: concept
weight: 36
---

<!-- overview -->
Workload resources such as ReplicaSets and ReplicationControllers keep a set number of Pods running. This page describes how the replica count is specified, how to observe it, and how to adjust it during the life of an application.

<!-- body -->
## The replica count field

The number of Pods to maintain is stored in `.spec.replicas`. The controller compares that number with the Pods that match its selector, and creates or deletes Pods to close the gap.

If you do not specify `.spec.replicas`, then it defaults to 2. A workload created from a manifest without the field therefore runs two Pods, which gives a basic level of redundancy without any extra configuration.

You can always write the value explicitly. Doing so makes a manifest easier to read and avoids surprises when the manifest is used with other tools:

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: frontend
spec:
  replicas: 2
  selector:
    matchLabels:
      tier: frontend
  template:
    metadata:
      labels:
        tier: frontend
    spec:
      containers:
      - name: server
        image: example.registry/frontend:stable
```

## Observing replicas

The `.status` section reports what the controller sees:

- `.status.replicas` is the number of Pods the controller has created.
- `.status.readyReplicas` is the number of Pods that pass their readiness checks.
- `.status.availableReplicas` is the number of Pods that have been ready long enough to count as available.

List these values with `kubectl get`:

```shell
kubectl get replicaset frontend
```

The output shows the desired, current and ready counts in separate columns. When desired and ready differ for a long period, run `kubectl describe` and read the events at the bottom of the output.

## Adjusting the count

Use `kubectl scale` for a quick adjustment:

```shell
kubectl scale replicaset/frontend --replicas=4
```

For a repeatable process, edit the manifest in version control and apply it again. When a HorizontalPodAutoscaler manages the workload, omit the `replicas` field from the manifest, otherwise each apply resets the count and the autoscaler has to correct it.

## Scaling to zero

A replica count of 0 is valid. The controller deletes all of its Pods, but the object, its selector and its Pod template stay in place. This pauses the workload without losing its configuration. Set a positive count to resume.

## Choosing a count

A good replica count depends on the purpose of the application:

- Stateless front ends usually need at least two replicas, so that one Pod can be restarted without an interruption.
- Workloads that elect a leader generally need an odd number of members.
- Background workers can be sized according to the throughput that the queue requires.

Replicas only help with availability when the Pods run in different failure domains. Use topology spread constraints or anti-affinity rules to keep replicas apart, and add a PodDisruptionBudget so that voluntary disruptions such as node drains do not remove all Pods at once.

## Which Pods are removed when scaling down

When the controller must delete Pods, it prefers to remove:

1. Pods that are not yet scheduled to a node.
2. Pods that are not ready.
3. Pods that have been ready for a shorter time.
4. Pods with more container restarts.

The `controller.kubernetes.io/pod-deletion-cost` annotation lets you influence the choice. Pods with a lower cost are removed first.

## Troubleshooting

- Compare `.spec.replicas` with `.status.readyReplicas`.
- Confirm that the selector matches the labels in the Pod template.
- Check ResourceQuota limits in the namespace, which can stop Pod creation.
- Check whether an autoscaler is overriding manual changes.

## {{% heading "whatsnext" %}}

* Learn about [ReplicaSets](/docs/concepts/workloads/controllers/replicaset/).
* Learn about [ReplicationControllers](/docs/concepts/workloads/controllers/replicationcontroller/).
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/).
