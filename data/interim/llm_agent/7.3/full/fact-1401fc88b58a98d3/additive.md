---
title: Inspecting the Node cgroup Hierarchy
content_type: task
weight: 40
---

<!-- overview -->

This page shows how to inspect the control group (cgroup) hierarchy on a node,
how to check which cgroup driver the `kubelet` and the container runtime are
using, and how to diagnose the most common mismatches.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need shell access to the node you want to inspect, with permission to read
files below `/sys/fs/cgroup`.

## Identify the cgroup version of the node

Linux nodes expose either the legacy (v1) or the unified (v2) cgroup
filesystem. Check which one is mounted:

```shell
stat -fc %T /sys/fs/cgroup/
```

* `tmpfs` means the node uses cgroup v1, with one mount per controller.
* `cgroup2fs` means the node uses the unified cgroup v2 hierarchy.

Record the answer. The directory layout you will see in the following sections
depends on it.

## Check the driver configured for the kubelet

The `kubelet` reads its cgroup driver from the `--cgroup-driver` flag or from
the `cgroupDriver` field of its configuration file. To find the effective
value on a node that uses a configuration file, run:

```shell
ps -o args= -C kubelet | tr ' ' '\n' | grep -E '^--(config|cgroup-driver)'
```

If the output shows `--config=<path>`, inspect that file:

```shell
grep -i cgroupDriver /var/lib/kubelet/config.yaml
```

When neither the flag nor the field is set, the `kubelet` uses its default
driver, which is `cgroupfs`.

## Check the driver used by the container runtime

The container runtime has its own cgroup driver setting. The `kubelet` and the
runtime must agree. For a Docker based node you can query the runtime
directly:

```shell
docker info --format '{{.CgroupDriver}}'
```

For other runtimes, look at the runtime configuration file and find the
setting that corresponds to the cgroup driver.

## Look at the pod slices or directories

After you know the driver, look at how the `kubelet` lays out pod cgroups.
With QoS classes enabled, Pods are grouped by QoS class below a top level
`kubepods` group:

```shell
ls /sys/fs/cgroup/memory/kubepods/
```

You should see directories for the `burstable` and `besteffort` classes.
Guaranteed Pods appear directly below `kubepods`, each in a directory named
after the Pod UID.

To see the full tree in a readable form on a systemd based node, use:

```shell
systemd-cgls --no-pager | head -n 40
```

## Diagnose a driver mismatch

A mismatch between the `kubelet` and the container runtime usually shows up as
one of the following symptoms:

* Pods stay in `ContainerCreating` and the `kubelet` log contains messages
  about failing to create a cgroup sandbox.
* The node reports a lower amount of allocatable resources than you expect.
* Pods start, but `kubectl top node` and the cgroup filesystem disagree about
  memory use.

To confirm, compare the two values you collected above. If they differ,
align them by changing the setting in the container runtime configuration or
in the `kubelet` configuration, then restart both services:

```shell
sudo systemctl restart containerd
sudo systemctl restart kubelet
```

{{< note >}}
Drain the node before you change the cgroup driver of a running node. Existing
Pods keep the cgroup paths that were created for them under the old driver, and
the safest way to move them is to recreate them.
{{< /note >}}

## Verify the result

After the restart, create a short lived Pod on the node and confirm that its
cgroup directory appears in the expected place:

```shell
kubectl run cgroup-check --image=busybox --restart=Never \
  --overrides='{"spec":{"nodeName":"<node-name>"}}' -- sleep 300
kubectl get pod cgroup-check -o jsonpath='{.metadata.uid}'
```

Search the cgroup tree for the printed UID. When the directory exists, the
`kubelet` and the container runtime agree on where Pod cgroups live. Delete the
test Pod when you are finished:

```shell
kubectl delete pod cgroup-check
```

## Keep a record

Add the observed cgroup version and driver to your node inventory. When you
build node images, validate both values as part of the image tests, so that
a mismatch is found before the node joins the cluster.

## {{% heading "whatsnext" %}}

* Read about reserving compute resources for system daemons.
* Learn how to configure a `kubelet` with a configuration file.
* Learn how to debug a node that stays `NotReady`.
