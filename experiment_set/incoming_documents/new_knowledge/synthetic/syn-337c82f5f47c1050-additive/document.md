---
title: Diagnosing Container Restarts
content_type: concept
weight: 35
---

<!-- overview -->

Containers in a Pod restart for many reasons: the application exits, a liveness probe
fails, or the node runs short of memory. This page explains how to recognize a restart
loop, how to find its cause, and what you can do to make a workload recover well.

<!-- body -->

## How restarts are governed

For a Pod, the `restartPolicy` field controls what the kubelet does after a container exits.
After containers in a Pod exit, the kubelet restarts them with an exponential back-off delay
(10s, 20s, 40s, …), that is capped at five minutes. Between attempts the container
waits in a `Waiting` state, and the Pod reports the reason `CrashLoopBackOff`.

A `CrashLoopBackOff` status does not describe a separate failure. It tells you that a
container keeps terminating and that the kubelet is waiting before the next attempt.
The real cause is in the container's last termination state.

## Observing a restart loop

Watch the Pod as it cycles:

```shell
kubectl get pod my-app -w
```

The `RESTARTS` column increases with every restart, and the `STATUS` column alternates
between `Running`, `Error` and `CrashLoopBackOff`.

For detail, describe the Pod:

```shell
kubectl describe pod my-app
```

Look at these parts of the output:

- **Last State**: the reason, the exit code and the start and finish times of the previous run.
- **Restart Count**: how many times the container has been restarted.
- **Events**: entries such as `Back-off restarting failed container`.

## Reading exit codes

The exit code in `Last State` often points straight to the cause:

| Exit code | Typical meaning |
| --- | --- |
| 0 | The process finished normally; check whether the container is meant to be long-running |
| 1 | The application reported a general error |
| 137 | The process received SIGKILL, often because it exceeded its memory limit |
| 143 | The process received SIGTERM, for example during shutdown |

When the reason is `OOMKilled`, raise the memory limit or reduce the application's
memory use.

## Reading the logs of the previous run

A container that has just restarted has a short log. To read the output from the run that
failed, ask for the previous instance:

```shell
kubectl logs my-app --previous
```

For a Pod with several containers, add `-c` and the container name.

## Probes that cause restarts

A failing liveness probe causes the kubelet to kill the container, which then follows the
restart policy. A probe that is too strict is a common cause of loops that have no
application error at all. To reduce false failures:

1. Give slow-starting applications a startup probe, so the liveness probe does not run too early.
1. Increase `timeoutSeconds` if the endpoint is slow under load.
1. Raise `failureThreshold` so a single slow response is not fatal.
1. Make sure the probe checks the application itself and not a remote dependency.

## Making a workload recover well

Some design choices shorten recovery after a crash:

- Keep start-up work small, so that a restarted container becomes ready quickly.
- Make the application safe to restart at any point, by writing state to a volume or a database.
- Use a Deployment or a StatefulSet, so that a controller replaces a Pod that cannot be repaired.
- Set resource requests and limits that match the real use of the application.

## Jobs and restarts

For a Job, the Pod `restartPolicy` must be `OnFailure` or `Never`. With `Never`, a failed
container leads to a fresh Pod, and the Job's `backoffLimit` counts those failures. With
`OnFailure`, the container is restarted in place on the same node.

## Quick checklist

1. Read `kubectl describe pod` for the exit code and reason.
1. Read `kubectl logs --previous` for the failing run.
1. Check probes and resource limits.
1. Run the image locally with the same command and environment.
1. Check that ConfigMaps, Secrets and volumes that the container needs are present.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Read about [Jobs](/docs/concepts/workloads/controllers/job/)
