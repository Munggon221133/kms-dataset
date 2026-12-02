---
title: Shutdown Hooks and Termination Budgets
content_type: concept
weight: 55
---

<!-- overview -->

This page describes how the time that a Pod is given to shut down is spent, and how
you can design your containers so that they finish their work inside that time.
It complements the description of Pod termination in the
[Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/) page.

<!-- body -->

## The termination budget

When a Pod is deleted, the kubelet gives its containers a limited amount of time
to stop. You can think of this time as a _termination budget_. The budget is
shared by everything that happens during shutdown:

1. The `preStop` hook of each container runs, if one is defined.
1. The container runtime sends the `TERM` signal to the main process of each container.
1. The process shuts down, and the kubelet waits for it to exit.
1. If the budget runs out, the kubelet sends `KILL` to anything that is still running.

The key point is that the `preStop` hook and the `TERM` handling draw on the _same_
budget. Time spent in a `preStop` hook is not added on top of the grace period; it
is taken out of it. If a hook uses the whole budget, the container receives `TERM`
with almost no time left to react.

By default, all deletes are graceful within 30 seconds. This default applies when
the Pod does not set its own value.

## Setting a budget for a Pod

The `terminationGracePeriodSeconds` field in the Pod spec sets the budget for that
Pod. Use it when your application needs more (or less) time than the default to
drain connections, flush buffers or hand over leadership.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: queue-worker
spec:
  terminationGracePeriodSeconds: 120
  containers:
  - name: worker
    image: example.com/queue-worker:1.4
    lifecycle:
      preStop:
        exec:
          command: ["/bin/sh", "-c", "/opt/worker/stop-accepting-jobs.sh"]
```

In this example the Pod can take up to 120 seconds to finish. If
`stop-accepting-jobs.sh` takes 20 seconds, the worker process has up to 100 seconds
left after the hook returns.

A value that you pass on the command line overrides the value in the Pod spec for
that one delete operation:

```shell
kubectl delete pod queue-worker --grace-period=10
```

## Choosing a good value

Pick a budget by measuring how long your application really needs. A few guidelines:

- Add together the longest expected `preStop` hook, the time to finish in-flight
  requests, and a safety margin.
- Keep the value as small as is safe. Nodes that are being drained wait for Pods
  to stop, so very large budgets slow down maintenance.
- For stateless web services behind a Service, a short `preStop` sleep can give
  the endpoints controller time to remove the Pod from the list of endpoints
  before the process begins to shut down.

## Skipping graceful termination

Setting a grace period of `0` asks the API server to remove the Pod object
immediately. Kubectl requires the `--force` flag together with `--grace-period=0`:

```shell
kubectl delete pod queue-worker --grace-period=0 --force
```

{{< caution >}}
A forced delete does not wait for the kubelet to confirm that the containers have
stopped. The Pod name can be reused while the old containers are still running on the
node. For StatefulSet Pods this can break the guarantee of at-most-one Pod per identity,
so use forced deletion only when you are sure the node is gone or the Pod is stuck.
{{< /caution >}}

## Checking how shutdown went

You can see whether your containers stopped inside the budget by looking at their
last state:

```shell
kubectl get pod queue-worker -o jsonpath='{.status.containerStatuses[0].lastState}'
```

An exit code of `137` usually means that the process was killed with `KILL` because it
did not stop in time. If you see this code regularly after deletes, either speed up
your shutdown logic or raise `terminationGracePeriodSeconds`.

## Patterns for slow shutdowns

Some workloads cannot finish quickly. Consider these patterns:

- **Checkpointing**: have the application save its progress regularly, so that the
  work lost on a hard kill is small.
- **Draining mode**: expose a readiness signal that turns false when shutdown begins,
  so that no new work arrives while existing work completes.
- **Idempotent tasks**: design jobs so that a task cut off by `KILL` can be retried
  safely by another Pod.

## Interaction with controllers

Workload controllers such as Deployments and StatefulSets create replacement Pods
according to their own rules. A Pod that is slow to terminate stays in the
`Terminating` state, and it still counts against some limits, for example the
unavailable Pods allowed in a rolling update. When you plan a rollout, take the
longest budget among your Pods into account, because it affects how long the rollout
takes overall.

## {{% heading "whatsnext" %}}

* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Learn how to [attach handlers to container lifecycle events](/docs/tasks/configure-pod-container/attach-handler-lifecycle-event/).
* Read about [Pod disruptions](/docs/concepts/workloads/pods/disruptions/).
