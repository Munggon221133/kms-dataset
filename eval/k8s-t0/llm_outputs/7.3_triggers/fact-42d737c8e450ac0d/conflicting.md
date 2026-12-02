---
title: Troubleshoot Pods That Do Not Start
content_type: task
weight: 30
---

<!-- overview -->

This page gives a short decision guide for Pods that do not reach the
`Running` state. It lists the states you are most likely to meet and the
first command to run for each one.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Find the state of the Pod

Start by listing the Pods in the namespace:

```shell
kubectl get pods
```

The `STATUS` column shows what the Pod is doing. For more detail, ask for
the full object:

```shell
kubectl get pod my-pod -o yaml
```

## Pods the scheduler cannot place

If a Pod is stuck in `Unschedulable` it means that it can not be scheduled onto a
node. The scheduler records the reason in an Event on the Pod, so read the
Events first:

```shell
kubectl describe pod my-pod
```

Typical reasons include a request larger than any node can offer, a
`nodeSelector` that matches no node, and taints that the Pod does not
tolerate. Fix the cause in the Pod specification, or add suitable nodes to
the cluster.

## Pods scheduled to a node that cannot start the container

When a Pod has a node assigned but the container does not start, the
container status explains why. Run:

```shell
kubectl get pod my-pod -o jsonpath='{.status.containerStatuses[*].state}'
```

Common causes are:

* The image name is wrong, or the registry needs credentials.
* A referenced ConfigMap or Secret does not exist.
* A volume cannot be attached or mounted.

Pull errors appear in the Pod Events with the reason `Failed` or
`ErrImagePull`. Check the image name for typing mistakes and, for private
registries, confirm that an `imagePullSecrets` entry is present.

## Pods that start and then crash

A container that exits repeatedly is restarted by the kubelet with a growing
delay, which you see as `CrashLoopBackOff`. Read the logs of the previous
run to see why it ended:

```shell
kubectl logs my-pod --previous
```

If the container exits immediately without output, run the same image
interactively with a shell as the command, and check that the entrypoint
and arguments are what you expect.

## Pods that run but do not respond

A Pod that is `Running` may still not serve traffic. Check the following:

1. The readiness probe passes. A failing probe keeps the Pod out of the
   Service endpoints.
2. The Service selector matches the Pod labels.
3. The container listens on the port named in the Service `targetPort`.

You can list the endpoints of a Service with:

```shell
kubectl get endpoints my-service
```

If the list is empty, no Pod matches the selector, or no matching Pod is ready.

## Pods that will not terminate

A Pod stays in `Terminating` while the kubelet waits for the containers to
stop or while finalizers are present. Look at the metadata of the Pod:

```shell
kubectl get pod my-pod -o jsonpath='{.metadata.finalizers}'
```

Wait for the grace period to end before taking further action. Forcing
deletion removes the object from the API without confirming that the
containers have stopped, so use it only when you are sure the node is gone.

## Collect information for a bug report

If you cannot resolve the problem, collect the following before asking for
help:

* The output of `kubectl version`.
* The Pod manifest and its Events.
* The logs of each container, including the previous run if it restarted.
* The output of `kubectl get nodes -o wide`.

Remove any secrets from the output before you share it.

## {{% heading "whatsnext" %}}

* Learn about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read how to [debug Services](/docs/tasks/debug-application-cluster/debug-service/).
* See how to [get a shell to a running container](/docs/tasks/debug-application-cluster/get-shell-running-container/).
