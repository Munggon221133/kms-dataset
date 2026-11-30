---
title: Pod Restart Behavior in Workload Controllers
content_type: concept
weight: 85
---

<!-- overview -->

Every Pod managed by a workload controller is restarted by the
{{< glossary_tooltip text="kubelet" term_id="kubelet" >}} when its containers exit.
This page describes how that restart behavior works in practice, and how to observe it,
so that you can tell a healthy restart cycle from a crash loop.

<!-- body -->

## Who restarts what

There are two levels of recovery in a cluster:

* The kubelet restarts **containers** inside a Pod, on the same node, according to the
  Pod's `restartPolicy`.
* The workload controller (a Deployment, ReplicaSet, DaemonSet or ReplicationController)
  replaces **Pods** that have been deleted, evicted, or that have disappeared along with
  their node.

The two mechanisms are independent. A container can restart many times without the
controller creating a replacement Pod, and a controller can create a replacement Pod
without any container restart having happened.

For the long-running controllers listed above, the `restartPolicy` in the Pod template is
`Always`, which is also the default when the field is omitted.

## Restart back-off

When a container keeps failing, the kubelet does not restart it in a tight loop. It applies
an exponential back-off delay between restarts, starting at ten seconds and doubling each time
(20s, 40s, and so on), capped at five minutes. The delay is reset after a container has run
for ten minutes without problems.

The back-off is visible in the Pod status as the `CrashLoopBackOff` reason. It is a
description of the waiting period, not a separate failure.

## Observing restarts

The `RESTARTS` column of `kubectl get pods` shows how many times the kubelet has restarted
containers in the Pod:

```shell
kubectl get pods -l app=my-app
```
```
NAME                      READY   STATUS             RESTARTS   AGE
my-app-5d59d67564-7xk2p   0/1     CrashLoopBackOff   6          9m
```

For the reason behind the last exit, look at the container's last state:

```shell
kubectl describe pod my-app-5d59d67564-7xk2p
```

Look for the `Last State` block, which lists the exit code, the reason (for example
`Error` or `OOMKilled`) and the start and finish times of the previous run.

To read the output of the container that crashed, rather than the one that is currently
starting, use the `--previous` flag:

```shell
kubectl logs my-app-5d59d67564-7xk2p --previous
```

## Restart counts and rollouts

Restarts of a container do not create a ReplicaSet revision and are not counted as a
rollout. A rollout is triggered only by a change to the Pod template. If you want a rollout
without editing the template contents, you can annotate the template, which modifies it and
causes the controller to create replacement Pods.

## Tips for reducing noisy restarts

* Set a [liveness probe](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
  with a generous `initialDelaySeconds`, or use a startup probe for slow-starting applications,
  so the kubelet does not kill a container that is still initializing.
* Set memory limits based on measured usage, since containers that exceed their limit are
  terminated and restarted.
* Handle the `SIGTERM` signal in your application so that shutdowns are clean and
  quick.
* Alert on a rising restart count rather than on any single restart.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/)
* Learn about [DaemonSets](/docs/concepts/workloads/controllers/daemonset/)
