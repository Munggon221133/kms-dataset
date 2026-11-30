---
title: Container Restart Behavior
content_type: concept
weight: 46
---

<!-- overview -->
Containers in a Pod can exit for many reasons. This page describes how the kubelet restarts them, how to read the restart information that Kubernetes records, and how to find the cause of repeated failures.

<!-- body -->
## How restarts happen

The kubelet restarts containers that exit, according to the `restartPolicy` of the Pod. Failed containers are restarted with an exponential back-off delay (30s, 60s, 120s ...), and the delay grows after each consecutive failure up to a fixed ceiling. While the kubelet waits, the container is shown in the state `Waiting` with the reason `CrashLoopBackOff`.

`CrashLoopBackOff` describes the waiting period between restart attempts. It does not identify the cause of the failure. To find the cause, look at the container's logs, its exit code and its probes.

## Reading the container status

Inspect the Pod:

```shell
kubectl get pod example-app -o wide
kubectl describe pod example-app
```

In the `Containers` section of the `describe` output, two fields are useful:

- `Last State` shows how the previous instance ended, with the exit code, the reason, and the start and finish times.
- `Restart Count` shows how many times the kubelet restarted the container.

To read the same data in a script:

```shell
kubectl get pod example-app -o jsonpath='{.status.containerStatuses[0].lastState}'
```

## Exit codes

| Exit code | Typical meaning |
|-----------|-----------------|
| 0 | The process finished normally. |
| 1 | The application reported a general error. |
| 126, 127 | The command could not be run or was not found in the image. |
| 137 | The process received SIGKILL, often because of the memory limit (`OOMKilled`). |
| 143 | The process received SIGTERM and stopped. |

If the reason is `OOMKilled`, raise the memory limit or reduce memory use in the application.

## Logs from the previous instance

After a restart, the current log can be empty. Request the previous instance's log:

```shell
kubectl logs example-app --previous
```

For a Pod with several containers, add `-c <container-name>`.

## Probes and restarts

A failing liveness probe makes the kubelet stop the container and start it again, even when the application is still running. Frequent causes include a wrong path or port, a timeout that is too short under load, and an initial delay that is too short for a slow start. Use a startup probe for applications that need a long time to initialize; liveness checks begin only after the startup probe succeeds.

## Restart policy

The `restartPolicy` field of the Pod spec accepts `Always`, `OnFailure` and `Never`, and the default is `Always`. The policy applies to all containers in the Pod, and it refers only to restarts by the kubelet on the same node. A Pod is not moved to a different node by the kubelet when its containers fail.

With `Never`, a failed container stays as it is, which makes it easier to inspect. With `OnFailure`, containers that exit with code 0 are not restarted, which suits batch-style work.

## Resource settings

Memory and CPU settings influence whether a container survives. A container that exceeds its memory limit is killed and restarted. A container that exceeds its CPU limit is throttled but is not killed. Set requests that reflect what the application normally uses, and limits that leave some headroom.

## Events

Events record what the kubelet and scheduler did. To list them in time order:

```shell
kubectl get events --field-selector involvedObject.name=example-app --sort-by=.lastTimestamp
```

Look for reasons such as `BackOff`, `Unhealthy` and `Killing`.

## Debugging an image that exits at once

If the container exits too fast to inspect, start a copy of the Pod with a different command, for example `sleep 3600`, then run the original command manually inside the container. That separates problems in the command from problems in the environment.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read about [configuring probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).
