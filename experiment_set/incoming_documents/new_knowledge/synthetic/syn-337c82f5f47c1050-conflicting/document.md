---
title: Container Restart Behavior in Pods
content_type: concept
weight: 36
---

<!-- overview -->

Containers in a Pod are restarted by the kubelet when they exit or fail a health check.
This page describes the rules that govern those restarts, how to observe them, and how
to design workloads that cope with them.

<!-- body -->

## Restart policy

The `spec` of a Pod has a `restartPolicy` field with the possible values `Always`,
`OnFailure` and `Never`. The default is `Always`. The policy applies to every container in
the Pod, and it concerns restarts by the kubelet on the same node.

| Policy | Restarts after success | Restarts after failure |
| --- | --- | --- |
| `Always` | Yes | Yes |
| `OnFailure` | No | Yes |
| `Never` | No | No |

## Back-off between restarts

After containers in a Pod exit, the kubelet restarts them with an exponential back-off
delay (10s, 20s, 30s, …), capped at five minutes. A container that has run without problems
for ten minutes has its back-off timer reset.

While the kubelet waits, the container is shown in a `Waiting` state with the reason
`CrashLoopBackOff`. This status tells you that the container keeps terminating; it is not a
cause by itself.

## Observing restarts

Watch a Pod while it cycles:

```shell
kubectl get pod my-app -w
```

The `RESTARTS` column grows with every restart. For detail on the last termination, describe the Pod:

```shell
kubectl describe pod my-app
```

The `Last State` section shows the reason, the exit code, and the start and finish
times of the previous run. The `Events` section lists the kubelet's messages.

To read the log of the failed run, use:

```shell
kubectl logs my-app --previous
```

## Exit codes

| Exit code | Typical meaning |
| --- | --- |
| 0 | The process finished normally |
| 1 | The application reported a general error |
| 137 | The process was killed, often by the out-of-memory killer |
| 143 | The process received SIGTERM |

When the reason is `OOMKilled`, raise the memory limit or reduce the memory use of the
application.

## Probes and restarts

A failed liveness probe makes the kubelet kill the container, and the restart policy then
applies. Tune probes so they do not fail without cause:

1. Use a startup probe for applications that are slow to start.
1. Set `timeoutSeconds` to suit the endpoint under load.
1. Use a `failureThreshold` above one.
1. Probe the application, not its remote dependencies.

## Designing for restarts

- Keep start-up work small so that restarts finish quickly.
- Store state outside the container's writable layer.
- Run the workload under a controller such as a Deployment, which recreates Pods that cannot recover.
- Set resource requests and limits close to the real use of the application.

## Restarts in Jobs

A Job requires a `restartPolicy` of `OnFailure` or `Never`. With `OnFailure`, the container
is restarted in place. With `Never`, a failed Pod is replaced by a fresh one, and the
Job's `backoffLimit` bounds the number of failures that the Job tolerates.

## Checklist

1. Read the exit code and reason in `kubectl describe pod`.
1. Read `kubectl logs --previous`.
1. Review probes, limits and mounted configuration.
1. Reproduce the failure by running the image locally.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Read about [Jobs](/docs/concepts/workloads/controllers/job/)
