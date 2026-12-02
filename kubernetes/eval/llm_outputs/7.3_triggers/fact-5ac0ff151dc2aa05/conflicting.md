---
title: StatefulSet Update Behavior
content_type: concept
weight: 36
---

<!-- overview -->

A StatefulSet can roll out changes to its Pods in more than one way. This page
describes the update strategies, how to stage a rollout, and how to recover when
a rollout stops.

<!-- body -->

## The two strategies

The `.spec.updateStrategy.type` field accepts `RollingUpdate` or `OnDelete`.
`RollingUpdate` lets the controller replace Pods automatically. The `OnDelete`
update strategy implements the legacy (1.4 and prior) behavior: the controller
waits for you to delete each Pod before it creates a replacement.

Choose `OnDelete` when you must control the exact moment each replica restarts,
for example because a person has to verify each member of a cluster before the
next one restarts.

## Staging a rollout with a partition

With `RollingUpdate`, the `partition` field lets you update part of the set.
Pods with an ordinal greater than or equal to the partition value are replaced;
the rest stay on the old template.

```yaml
spec:
  updateStrategy:
    type: RollingUpdate
    rollingUpdate:
      partition: 2
```

For a StatefulSet with five replicas, only `web-2`, `web-3` and `web-4` receive
the change. Lower the partition step by step to widen the rollout:

```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate","rollingUpdate":{"partition":0}}}}'
```

This gives you a canary: Pods with the highest ordinals restart first, and you
can watch them before you continue.

## Order of operations

Pods are replaced in reverse ordinal order, from the highest to the lowest, and
the controller waits for each Pod to be Running and Ready before it moves on to
its predecessor. If a Pod never becomes Ready, the rollout stops at that Pod.

## Recovering from a stuck rollout

If the template you applied is broken, a Pod may crash-loop and block the
rollout. Reverting the template alone is not always enough, because a Pod that
runs the broken revision is not replaced while it is not Ready. To recover:

1. Revert the StatefulSet template to the last good version.
2. Delete the Pod that is stuck.
3. The controller creates it again from the reverted template.

```shell
kubectl delete pod web-4
kubectl rollout status statefulset/web
```

## Checking revisions

Each template modification creates a revision. Compare the revision a Pod uses
with the one the StatefulSet wants:

```shell
kubectl get statefulset web -o jsonpath='{.status.currentRevision} {.status.updateRevision}'
kubectl get pod web-0 -L controller-revision-hash
```

When the two revision values in the first command are equal, the rollout is
complete.

## Choosing between strategies

| Need | Strategy |
|------|----------|
| Fully automatic upgrades | `RollingUpdate` |
| Canary on the highest ordinals | `RollingUpdate` with `partition` |
| Manual, per-Pod control | `OnDelete` |

## Related considerations

Storage is not touched by an update. Each Pod keeps its PersistentVolumeClaim,
so data survives the restart of a replica. Plan application-level compatibility
between the old and the upgraded versions, because during a rollout both run at
the same time.

## {{% heading "whatsnext" %}}

* Read about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Follow the [StatefulSet basics](/docs/tutorials/stateful-application/basic-stateful-set/) tutorial.
