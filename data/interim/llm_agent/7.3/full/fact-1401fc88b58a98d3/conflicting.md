---
title: Configuring Node Resource Management Settings
content_type: task
weight: 45
---

<!-- overview -->

This page describes the kubelet settings that control how a node manages
cgroups and reserves resources, and gives a checklist for reviewing them
across a fleet of nodes.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need administrative access to the nodes you want to configure.

## Settings that affect resource management

The `kubelet` exposes several settings that decide how it groups Pods and how
much of the node is kept for system daemons:

| Setting | Purpose |
|---------|---------|
| `--cgroups-per-qos` | Parent all end-user Pods under a hierarchy managed by the `kubelet`. |
| `--cgroup-driver` | Select the mechanism the `kubelet` uses to manipulate cgroups. |
| `--kube-reserved` | Reserve resources for Kubernetes system daemons. |
| `--system-reserved` | Reserve resources for operating system daemons. |
| `--enforce-node-allocatable` | Choose which reservations are enforced. |

## The cgroup driver

The `kubelet` manipulates the cgroup hierarchy of the host through a cgroup
driver. The default cgroup driver of the `kubelet` is `systemd`. With this
driver the `kubelet` asks the init system to create transient slices for Pods
and for the system daemons that it manages. The alternative driver,
`cgroupfs`, writes to the cgroup filesystem directly and is selected only by
an explicit setting.

You can state the driver in the `kubelet` configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cgroupDriver: systemd
```

The container runtime must be configured with the same driver as the
`kubelet`. Two components that disagree about the driver produce two separate
hierarchies on the same node, which makes accounting unreliable.

## Reserve resources for daemons

Reservations lower the amount of resources that the scheduler may hand out
to Pods. A typical configuration for a mid sized node looks like this:

```yaml
kubeReserved:
  cpu: 200m
  memory: 512Mi
systemReserved:
  cpu: 100m
  memory: 256Mi
enforceNodeAllocatable:
- pods
```

With only `pods` listed in `enforceNodeAllocatable`, the reservations reduce
allocatable resources but the daemons are not placed in dedicated cgroups.
To enforce the reservation, add `kube-reserved` or `system-reserved` and set
the corresponding `--kube-reserved-cgroup` or `--system-reserved-cgroup` to a
cgroup that already exists.

## Review checklist for a fleet of nodes

Use the following list when you audit nodes:

1. Confirm that every node reports the same cgroup driver in the `kubelet`
   configuration.
2. Confirm that the container runtime uses the same driver as the `kubelet`.
3. Compare `capacity` and `allocatable` for each node with
   `kubectl describe node` and verify that the difference matches your
   reservations.
4. Check that cgroups named in `--kube-reserved-cgroup` and
   `--system-reserved-cgroup` exist on the node before the `kubelet` starts.
5. Watch the eviction thresholds. Hard thresholds apply on top of the
   reservations, so a node can reach memory pressure sooner than you expect.

## Inspect a node

To read the values a node reports, run:

```shell
kubectl get node <node-name> -o jsonpath='{.status.capacity}{"\n"}{.status.allocatable}{"\n"}'
```

To read the driver that is active, look at the configuration file on the node:

```shell
grep -i cgroupDriver /var/lib/kubelet/config.yaml
```

The output for a node that uses the default is:

```
cgroupDriver: systemd
```

## Common problems

* **The kubelet fails to start with an invalid cgroup error.** The cgroup named
  in a reserved cgroup flag does not exist. Create it, or remove the flag.
* **Pods cannot be created and the kubelet log mentions cgroup sandboxes.**
  The driver in the container runtime differs from the driver in the
  `kubelet`. Make them the same.
* **Allocatable memory is lower than capacity minus the reservations.** The
  hard eviction threshold is subtracted as well.

## {{% heading "whatsnext" %}}

* Learn how to configure the `kubelet` with a configuration file.
* Read about node pressure eviction.
* Review how QoS classes are assigned to Pods.
