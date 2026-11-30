---
title: Locating Logs on Cluster Nodes
content_type: concept
weight: 76
---

<!-- overview -->

This page explains where the different kinds of logs are stored on a
Kubernetes node, and how to read them when you troubleshoot a cluster.

<!-- body -->

## Kinds of logs on a node

A node produces three groups of logs:

* Logs of containers that run your workloads.
* Logs of system components that run as services on the host.
* Logs of system components that run inside containers.

Each group is stored in a different way, so it helps to identify which group the
component you are investigating belongs to.

## Container logs

The container runtime writes the standard output and standard error of each
container to a file on the node. The `kubelet` exposes these files through the
API, so you rarely need to open them by hand:

```shell
kubectl logs <pod-name> -c <container-name>
```

To read the logs of the previous instance of a restarted container, add the
`--previous` flag.

## System components on the host

The `kubelet` and the container runtime run on the host. On machines with
systemd, they write to journald. Read them with `journalctl`:

```shell
journalctl -u kubelet --no-pager | tail -n 100
journalctl -u containerd -n 200
```

Otherwise, they write to `.log` files in the `/var/lib/kubernetes/logs`
directory. List the files and read the most recent lines:

```shell
ls -l /var/lib/kubernetes/logs
tail -n 100 /var/lib/kubernetes/logs/kubelet.log
```

## System components in containers

Components such as the scheduler and `kube-proxy` run in containers. System
components inside containers always write to `.log` files in the
`/var/lib/kubernetes/logs` directory, bypassing the default logging
mechanism. You can read them directly on the node:

```shell
sudo tail -f /var/lib/kubernetes/logs/kube-scheduler.log
```

On a cluster where the control plane runs as static Pods, you can also use
`kubectl logs` for most components:

```shell
kubectl logs -n kube-system kube-scheduler-<node-name>
```

## Rotating component logs

The `.log` files in the `/var/lib/kubernetes/logs` directory grow without
bound unless you rotate them. A `logrotate` rule for these files could look
like this:

```
/var/lib/kubernetes/logs/*.log {
    daily
    rotate 5
    compress
    missingok
    copytruncate
}
```

Choose retention values that match the disk capacity of the node and your
requirement for history.

## Verbosity of component logs

Most components accept a `-v` flag that controls the verbosity level:

| Level | Typical use |
|-------|-------------|
| `-v=0` | Messages that operators always want to see. |
| `-v=2` | A reasonable default for most clusters. |
| `-v=4` | Debug level information. |
| `-v=6` | Request level detail. |

Raise the level only for as long as you investigate a problem, because high
verbosity produces a large volume of output.

## Collect logs for a support case

When you collect data for a bug report, gather the following from each
affected node:

1. The journald output for the `kubelet` and the container runtime.
2. The `.log` files in the `/var/lib/kubernetes/logs` directory.
3. The output of `kubectl describe node` and `kubectl get events`.
4. The version of every component.

Compress the files into one archive and review them for secrets before you
share them.

## Common questions

**Why is a log file empty?** The component may write to journald on this
machine. Check with `journalctl` first.

**Why do I see only part of a Pod log?** The container runtime or the
`kubelet` may rotate container logs, which limits how much history stays on
the node.

## {{% heading "whatsnext" %}}

* Read about the logging architecture.
* Learn how to set up node level log collection.
* Review how to debug running Pods.
