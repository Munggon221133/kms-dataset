---
title: Diagnosing Restarting Containers
content_type: concept
weight: 45
---

<!-- overview -->
A container that keeps exiting is one of the most common problems in a cluster. This page explains how to recognize a restart loop, which fields and events to inspect, and which settings influence how often a container is restarted.

<!-- body -->
## How restarts happen

The kubelet is responsible for restarting containers that exit, according to the `restartPolicy` of the Pod. Failed containers are restarted with an exponential back-off delay (10s, 20s, 40s ...), and the kubelet waits for longer after each consecutive failure. While it waits, the container is shown in the state `Waiting` with the reason `CrashLoopBackOff`.

`CrashLoopBackOff` is not an error in its own right. It describes the waiting period between restart attempts of a container that keeps failing, and the real cause is almost always found in the container's logs, its exit code or its probes.

## Reading the container status

Start with the Pod's status:

```shell
kubectl get pod example-app -o wide
kubectl describe pod example-app
```

In the output of `kubectl describe`, look at the `Containers` section. Two fields are especially helpful:

- `Last State` shows how the previous instance of the container ended, including the exit code, the reason and the start and finish times.
- `Restart Count` shows how many times the kubelet has restarted the container.

You can read the same information in a machine-friendly form:

```shell
kubectl get pod example-app -o jsonpath='{.status.containerStatuses[0].lastState}'
```

## Common exit codes

The exit code in `Last State` often points directly at the cause:

| Exit code | Typical meaning |
|-----------|-----------------|
| 0 | The process finished normally. With `restartPolicy: Always` it is still restarted. |
| 1 | The application reported a general error. |
| 126, 127 | The command could not be run or was not found in the image. |
| 137 | The process received SIGKILL, often because it exceeded its memory limit (`OOMKilled`). |
| 143 | The process received SIGTERM and stopped. |

A reason of `OOMKilled` means that the container went beyond its memory limit. Raise the limit, or reduce the memory use of the application.

## Reading logs from the previous instance

When a container has just restarted, its current log may be empty. Ask for the log of the previous instance instead:

```shell
kubectl logs example-app --previous
```

For a Pod with several containers, add `-c <container-name>` to choose one.

## Probes that cause restarts

Not every restart is caused by the application crashing. A failing liveness probe makes the kubelet stop the container and start it again. Typical causes include:

- A probe path or port that does not match what the application serves.
- A `timeoutSeconds` value that is shorter than the application needs when it is under load.
- An `initialDelaySeconds` value that is too short for a slow start-up.

For applications that need a long time to start, use a startup probe. The kubelet does not run liveness checks until the startup probe succeeds, which avoids restarts during initialization.

## Settings that influence restarts

- `restartPolicy` controls whether exited containers are restarted at all. With `Never`, the kubelet leaves a failed container as it is.
- Resource requests and limits affect whether the container is killed for memory pressure.
- `terminationGracePeriodSeconds` controls how long the kubelet waits for a clean shutdown before it forces the container to stop.

## Checking events

Events record what the kubelet and scheduler did. Sort them by time to see the sequence of failures:

```shell
kubectl get events --field-selector involvedObject.name=example-app --sort-by=.lastTimestamp
```

Look for entries with reasons such as `BackOff`, `Unhealthy` and `Killing`.

## Debugging an image that exits immediately

If the container exits so fast that you cannot inspect it, start a copy of the Pod with a different command, such as `sleep 3600`, and run the original command by hand inside the container. This separates problems with the command itself from problems with the environment.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read about [configuring liveness, readiness and startup probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).
* Read about [debugging Pods](/docs/tasks/debug-application-cluster/debug-application/).
