---
title: Find Out Which Scheduler Placed a Pod
content_type: task
weight: 25
---

<!-- overview -->

When a cluster runs more than one scheduler, or one scheduler with several profiles,
you often need to answer a simple question: which scheduler is responsible for this
pod, and did it do its job? This page shows how to answer it with `kubectl`, and how
to diagnose pods that stay in the `Pending` state because no scheduler claims them.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You should already have a cluster with at least one scheduler running. If you want
to try the examples with a second scheduler, follow
[Configure Multiple Schedulers](/docs/tasks/extend-kubernetes/configure-multiple-schedulers/) first.

<!-- steps -->

## Read the requested scheduler from the pod

Every pod records the scheduler it asks for in `spec.schedulerName`. Print it for one
pod:

```shell
kubectl get pod my-pod -o jsonpath='{.spec.schedulerName}{"\n"}'
```

When a pod manifest does not set the field, the API server fills in the name of the
default scheduler, which is `default-scheduler`. This means the field is always
populated on objects you read back, even if your manifest never mentioned it.

To see the requested scheduler for every pod in a namespace, use custom columns:

```shell
kubectl get pods -n my-namespace \
  -o custom-columns=NAME:.metadata.name,SCHEDULER:.spec.schedulerName,NODE:.spec.nodeName
```

## Read the scheduling event

The scheduler that binds a pod to a node also records an event. The event carries the
name of the component that produced it, which tells you who actually made the
decision:

```shell
kubectl get events --field-selector involvedObject.name=my-pod,reason=Scheduled \
  -o custom-columns=REASON:.reason,FROM:.source.component,MESSAGE:.message
```

The `FROM` column shows the scheduler that bound the pod. If the requested scheduler
and the scheduler in the event differ, check whether you run extra components that
bind pods on their own.

## Diagnose a pod that stays Pending

A pod that names a scheduler which is not running is never scheduled. The pod stays
`Pending`, and no `Scheduled` or `FailedScheduling` event appears, because no
scheduler looks at it.

Check for this case:

```shell
kubectl get pod my-pod -o jsonpath='{.status.phase} {.spec.schedulerName}{"\n"}'
kubectl describe pod my-pod
```

If the phase is `Pending`, the node name is empty and the events list is empty, take
these steps:

1. Confirm that the scheduler named in `spec.schedulerName` is deployed:

   ```shell
   kubectl get pods -n kube-system | grep scheduler
   ```

2. Compare the name in the pod spec with the name configured in the scheduler's
   profile. A single mistyped character is enough to leave a pod unclaimed.
3. Check the scheduler logs for errors about leader election or configuration
   parsing.

## Count pods per scheduler

A quick summary helps you see how load is distributed:

```shell
kubectl get pods -A -o jsonpath='{range .items[*]}{.spec.schedulerName}{"\n"}{end}' \
  | sort | uniq -c
```

The output lists each scheduler name with the number of pods that request it.

## Clean up

Remove any pods you created for the examples:

```shell
kubectl delete pod my-pod
```

## {{% heading "whatsnext" %}}

* Read about [scheduler configuration](/docs/reference/scheduling/config/).
* Read about [assigning pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
