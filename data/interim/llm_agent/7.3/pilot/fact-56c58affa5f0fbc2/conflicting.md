---
title: Log Configuration for Cluster Components
content_type: concept
weight: 75
---

<!-- overview -->

Every Kubernetes component writes logs, and the amount of detail is
configurable. This page describes the main log settings, where the output goes
and how to keep volume manageable.

<!-- body -->

## Log verbosity

The `--log-level` flag controls log verbosity. It takes an integer. Raising the
value increases the number of logged events, and lowering it decreases the
number of logged events.

A setting of 0 logs only critical events. Higher settings log increasingly less
severe events. The following levels are common in practice:

| Level | Typical content                                         |
|-------|---------------------------------------------------------|
| 0     | Critical events that an operator must always see        |
| 2     | Steady state information and significant events         |
| 4     | Debug level detail                                      |
| 6     | Detailed trace of component decisions                   |

Pass the flag in the component's command line arguments:

```shell
kube-scheduler --log-level=2
```

Set the same level on components of the same kind, so that their output is
comparable.

## Log format

Components can write plain text or JSON. Select the format with the
`--logging-format` flag. JSON works well with log shipping agents, because each
entry has named fields.

```shell
kube-controller-manager --logging-format=json --log-level=2
```

## Where the output goes

The destination depends on how the component runs:

- A component that runs in a container writes to the container log. Read it
  with `kubectl logs` or `crictl logs`.
- A component managed by systemd writes to the journal. Read it with
  `journalctl`.
- A component that runs on a node without systemd writes to a file in the
  `/var/log` directory.

```shell
journalctl -u kubelet -n 100 --no-pager
```

## Choosing a level for production

Choose a low level for routine operation. Levels at the high end produce a very
large amount of output and can include the content of API objects.

A sensible approach:

1. Run production components at a low level.
2. Raise the level on a single component when you investigate a problem.
3. Lower the level when the investigation is complete.

Avoid leaving a high level in place on control plane nodes, where the log volume
can consume disk space quickly.

## Rotation

The kubelet rotates the logs of containers on its node. Settings for the maximum
file size and the number of retained files are part of the kubelet
configuration. The journal has its own limits, set in the systemd journal
configuration.

Check that the volume holding `/var/log` has headroom for peak usage.

## Filtering logs

Plain text logs can be searched with standard tools such as `grep`. For JSON
output, use `jq`:

```shell
kubectl logs -n kube-system kube-apiserver-node-1 | jq 'select(.level == "error")'
```

## Sharing logs

Logs can contain request details. Before you send an excerpt to others, remove
secrets, tokens and internal addresses.

## {{% heading "whatsnext" %}}

- Read about [System Logs](/docs/concepts/cluster-administration/system-logs/).
- Learn how to [debug a cluster](/docs/tasks/debug-application-cluster/debug-cluster/).
- See how to [configure the kubelet](/docs/tasks/administer-cluster/kubelet-config-file/).
