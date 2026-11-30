---
title: Troubleshooting with Component Logs
content_type: concept
weight: 70
---

<!-- overview -->

Logs from Kubernetes components are the first place to look when a cluster
misbehaves. This page gives a practical approach to choosing log levels,
collecting logs from different kinds of components and keeping log volume under
control.

<!-- body -->

## Choosing a log level

The `-v` flag controls log verbosity. The following levels are a useful
convention when you debug a component:

| Level | Typical content                                              |
|-------|--------------------------------------------------------------|
| 0     | Critical events that an operator must always see             |
| 2     | Useful steady state information and significant changes      |
| 4     | Debug level detail                                           |
| 5     | Trace level detail                                           |
| 8     | Request and response bodies, for short debugging sessions    |

Start at a low level and raise it only for the component you are investigating.
Higher levels write much more data, and at the highest levels the output may
contain the content of API objects.

## Raising the level for a single component

Change the level on one component at a time, so that you can attribute the extra
output to it. For a component run by systemd, add the flag to the unit's
arguments and restart it:

```shell
systemctl edit kubelet
systemctl restart kubelet
```

For a component that runs as a static Pod, edit the manifest in the manifest
directory of the node. The kubelet recreates the Pod with the arguments you
specified.

Return to the original level when you have finished. A verbose setting left in
place can fill the disk of a control plane node.

## Where the logs are

The location depends on how the component runs:

- Components in containers write to the container log. Read them with
  `kubectl logs` when the API server is reachable.
- When the API server is not reachable, read the files in `/var/log/containers`
  on the node, or use `crictl logs`.
- Components that run under systemd write to the journal. Read them with
  `journalctl -u kubelet`.

```shell
journalctl -u kubelet --since "30 min ago" --no-pager | tail -n 200
```

## Correlating events

A single user action usually touches several components. To follow one request:

1. Find the object name or UID in the API server log.
2. Search for the same name in the controller manager and scheduler logs.
3. On the node that received the Pod, search the kubelet log for the Pod UID.

Compare timestamps across components. Check that node clocks are synchronized
first, because skew can make events appear to occur in the wrong order.

## Structured output

Components can write logs as text or as JSON. JSON output is easier to filter
with tools such as `jq`:

```shell
kubectl logs -n kube-system kube-scheduler-node-1 | jq 'select(.msg != null)'
```

A consistent format also helps log shipping agents parse fields without custom
rules.

## Rotation and retention

Container logs are rotated by the kubelet according to its configuration, and
logs of components under systemd are limited by the journal's size settings.
Plan retention so that logs survive long enough to cover an incident, and ship
them to a central store if nodes are short lived.

Check these items on each node type:

- The maximum size and number of rotated container log files.
- The journal size limit.
- Free space on the volume that holds `/var/log`.

## Sensitive data

Verbose logs can include request details. Before you share a log excerpt with
others, review it for secrets, tokens and addresses that you do not wish to
publish.

## {{% heading "whatsnext" %}}

- Read about [System Logs](/docs/concepts/cluster-administration/system-logs/).
- Learn how to [debug a cluster](/docs/tasks/debug-application-cluster/debug-cluster/).
- See how to [configure the kubelet](/docs/tasks/administer-cluster/kubelet-config-file/).
