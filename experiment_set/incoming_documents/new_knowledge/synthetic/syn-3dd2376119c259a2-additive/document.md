---
title: Tuning Pod Termination for StatefulSets
content_type: task
weight: 55
---

<!-- overview -->
This page shows how to plan the shutdown of StatefulSet Pods: how the grace
period interacts with `preStop` hooks, readiness, and rolling updates, and how to
observe a termination in progress.

## {{% heading "prerequisites" %}}

You need a running StatefulSet and `kubectl` access to the cluster. Read
[StatefulSets](/docs/concepts/workloads/controllers/statefulset/) first if you
are unfamiliar with ordered termination.

<!-- steps -->

## How termination works

When a StatefulSet Pod is deleted, the kubelet runs these steps in order:

1. The Pod is marked as terminating and removed from Service endpoints.
2. The `preStop` hook of each container runs, if one is defined.
3. The container receives `SIGTERM`.
4. If the container is still running after the grace period, it receives
   `SIGKILL`.

The grace period is set with `pod.Spec.TerminationGracePeriodSeconds` in the Pod
template, and it defaults to 30 seconds. The StatefulSet should not specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0.

## Size the grace period

The grace period must cover the `preStop` hook and the time the application needs
to flush data, hand over leadership and close connections. Measure these times in
a test environment and add a margin.

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: db
spec:
  serviceName: db
  replicas: 3
  selector:
    matchLabels:
      app: db
  template:
    metadata:
      labels:
        app: db
    spec:
      terminationGracePeriodSeconds: 120
      containers:
      - name: db
        image: example/db:1.0
        lifecycle:
          preStop:
            exec:
              command: ["/bin/sh", "-c", "db-admin step-down && sleep 5"]
```

The time spent in the `preStop` hook counts against the grace period. A hook that
takes 100 seconds leaves only 20 seconds in the example above for the process to
stop after `SIGTERM`.

## Override the period for one deletion

You can shorten or lengthen the period for a single deletion without editing the
template:

```shell
kubectl delete pod db-1 --grace-period=60
```

Use this for planned maintenance on a single replica. Passing `--grace-period=1`
shortens the wait but does not skip the `preStop` hook.

## Watch a termination

Follow the Pod while it shuts down:

```shell
kubectl get pod db-1 -w
```

The `STATUS` column shows `Terminating` until the process exits and the kubelet
reports completion. Check the events for hook failures:

```shell
kubectl describe pod db-1
```

A `FailedPreStopHook` event means the hook exited with an error or timed out.

## Rolling updates and ordering

With the default `OrderedReady` policy, the controller terminates Pods in reverse
ordinal order and waits for each Pod to be fully gone before it deletes the next.
Total update time is therefore roughly the number of replicas multiplied by the
time each Pod needs to stop and become ready again.

For large sets, consider `podManagementPolicy: Parallel` when the application does
not depend on ordering. Parallel management applies to scaling operations; update
order is controlled by the `updateStrategy`.

## Interaction with PodDisruptionBudgets

Voluntary disruptions such as node drains respect a PodDisruptionBudget. A drain
evicts a StatefulSet Pod, waits for the grace period, and only then proceeds to
the next. Set `maxUnavailable: 1` for quorum-based systems so that a drain never
removes a majority of replicas.

## Troubleshooting

* A Pod that stays in `Terminating` past its grace period often has a node that is
  unreachable. Check the node with `kubectl get node`.
* If the application does not handle `SIGTERM`, shells used as the entrypoint may
  not forward the signal. Use `exec` in the entrypoint script.
* Hooks that depend on network calls should have their own timeouts shorter than
  the grace period.

## {{% heading "whatsnext" %}}

* Read about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
