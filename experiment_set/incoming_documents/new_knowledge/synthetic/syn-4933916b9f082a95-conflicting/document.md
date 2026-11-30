---
title: Troubleshoot Pods That Are Assigned to a Node
content_type: task
weight: 40
---

<!-- overview -->

This page helps you work out what is wrong with a Pod that the scheduler has
already assigned to a node, but whose containers are not running. It lists
the states you can observe and the commands that give the most information
for each one.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Confirm the node assignment

First check that a node has been chosen. The `NODE` column in the wide
output shows it:

```shell
kubectl get pod my-pod -o wide
```

If the column is empty, the scheduler has not placed the Pod yet, and you
should look at scheduling events instead. If a node name is present, continue
with the steps below.

## Inspect the Pod state

A Pod that is stuck in the `ContainerCreating` state has been scheduled to a
worker node, but it can't run on that machine. The kubelet on that node is
preparing the sandbox, the network or the volumes, and has not yet started
the containers. Print the Events to see which step is slow or failing:

```shell
kubectl describe pod my-pod
```

Look at the last few lines of the output. Messages that mention a volume,
a network plugin or an image point you to the relevant section below.

## Volumes that cannot be mounted

A volume that cannot be attached keeps a Pod from running. Typical
messages are `FailedAttachVolume` and `FailedMount`. Check these items:

* The PersistentVolumeClaim is bound:

  ```shell
  kubectl get pvc
  ```

* The referenced ConfigMap or Secret exists in the namespace of the Pod.
* The volume is not attached to another node with a single-node access mode.

## Network setup failures

The container runtime asks the network plugin to configure the Pod network
before any container starts. If the plugin is unhealthy, the Events contain
messages such as `FailedCreatePodSandBox`. Verify that the plugin Pods in the
`kube-system` namespace are running on the affected node:

```shell
kubectl get pods -n kube-system -o wide --field-selector spec.nodeName=my-node
```

## Image problems

If the Events show `ErrImagePull` or `ImagePullBackOff`, the node cannot get
the image. Verify the image name and tag, make sure it exists in the
registry, and confirm that an `imagePullSecrets` entry is set for private
registries. You can test the pull from the node with its runtime client.

## Node problems

Sometimes the node is the cause. Check its conditions and resources:

```shell
kubectl describe node my-node
```

Pay attention to `Ready`, `DiskPressure`, `MemoryPressure` and `PIDPressure`.
A node under pressure may be slow to start additional containers. Also look at the
kubelet log on the node, for example with `journalctl -u kubelet`, for errors
that happened at the time the Pod was created.

## Check the number of Pods per node

Each node has a limit on the number of Pods it can run, set by the kubelet
`maxPods` option. A node at its limit cannot start further Pods even when CPU
and memory are available. Compare the count with the limit:

```shell
kubectl get pods --all-namespaces --field-selector spec.nodeName=my-node --no-headers | wc -l
kubectl get node my-node -o jsonpath='{.status.allocatable.pods}{"\n"}'
```

## Collect the details

If the cause is still unclear, gather the following information before you
ask for help:

1. The YAML of the Pod and its Events.
2. The output of `kubectl describe node` for the assigned node.
3. The kubelet log from the node, covering the time of the failure.
4. The container runtime log, if the problem concerns the sandbox.

Remove credentials from every file before you share it.

## {{% heading "whatsnext" %}}

* Learn about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read about [Pod and container states](/docs/concepts/workloads/pods/pod-lifecycle/#container-states).
* See how to [debug Services](/docs/tasks/debug-application-cluster/debug-service/).
