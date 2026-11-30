---
title: Safe Shutdown of Stateful Workloads
content_type: task
weight: 56
---

<!-- overview -->
This page describes practices for stopping stateful Pods without losing data or
splitting a cluster, and the settings that control how long a Pod has to stop.

## {{% heading "prerequisites" %}}

You need a running StatefulSet and `kubectl` access to the cluster.

<!-- steps -->

## Why shutdown matters

A stateful application often holds data in memory that must be written out, or
holds a role such as primary or leader that must be passed on. A process that is
killed too early can corrupt data or leave other replicas waiting for a leader
that is gone.

## The grace period

Every Pod has a termination grace period. It is the time between the moment the
kubelet asks containers to stop and the moment it forces them. The setting is
`pod.Spec.TerminationGracePeriodSeconds`, and the default is 30 seconds.

A StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of
less than 30. Values below this give the application too little time to finish
writes and hand over its role. Choose a larger value if the application needs it:

```yaml
spec:
  template:
    spec:
      terminationGracePeriodSeconds: 90
```

## Using preStop hooks

A `preStop` hook runs before the stop signal is sent. Use it to tell the
application to drain connections or to step down:

```yaml
lifecycle:
  preStop:
    exec:
      command: ["/bin/sh", "-c", "app-admin drain"]
```

The hook runs inside the grace period, so size the period to cover both the hook
and the time the process needs after the signal.

## Handling signals

The container process receives `SIGTERM` first. Make sure the main process is the
one that handles it. When a shell script is the entrypoint, start the real
program with `exec`, so the signal reaches it:

```shell
#!/bin/sh
exec /usr/local/bin/app --config /etc/app/app.conf
```

## Deleting a single Pod

To remove one replica for maintenance, delete the Pod and let the controller
re-create it:

```shell
kubectl delete pod web-2
```

Check progress with:

```shell
kubectl get pod web-2 -w
```

The Pod shows `Terminating` until the process exits. The controller creates the
replacement with the same name and the same persistent volume claim.

## Draining a node

When you drain a node, each Pod on it is evicted in turn and receives the full
grace period. Combine a drain with a PodDisruptionBudget, so that the number of
unavailable replicas stays within what the application can tolerate:

```yaml
apiVersion: policy/v1beta1
kind: PodDisruptionBudget
metadata:
  name: web-pdb
spec:
  maxUnavailable: 1
  selector:
    matchLabels:
      app: web
```

## Checking the result

After a Pod stops, confirm that the application shut down cleanly by reading its
logs from the previous container instance:

```shell
kubectl logs web-2 --previous
```

Look for the application's own shutdown messages. If they are missing, the process
was probably killed before it could finish, and the grace period should be
reviewed.

## Troubleshooting

* A Pod stuck in `Terminating` often runs on a node that is not reporting. Check
  the node status first.
* Hooks with no timeout can consume the whole grace period. Add a timeout inside
  the hook command.
* Repeated forced kills point to a grace period that is too small for the
  application.

## {{% heading "whatsnext" %}}

* Read about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
