---
title: Managing Log Volume in a Cluster
content_type: concept
weight: 66
---

<!-- overview -->

This page describes how to keep the logs of Kubernetes system components useful
and affordable. It covers verbosity, rotation, retention and collection.

<!-- body -->

## Log verbosity

The `--verbosity` flag controls log verbosity. Increasing the value increases the
number of logged events, and decreasing the value decreases the number of logged
events. A setting of 0 logs only critical events.

Choose the lowest level that answers your question. A busy component at a high
level can produce many times more output than at the default level.

| Level | Typical use |
|-------|-------------|
| 0     | Events that an operator must always see. |
| 2     | Reasonable default for a healthy cluster. |
| 4     | Debug-level detail for a specific problem. |
| 6     | Display requested resources. |

Set the flag in the container `command` of a static Pod manifest, or in the
arguments of the service unit for the kubelet.

## Log location

Components that run in a container write to the container log, which the
container runtime stores on the node and `kubectl logs` can read. Components
that do not run in a container write to journald when systemd is present, and to
`.log` files under `/var/log` otherwise.

Read container logs with:

```shell
kubectl logs -n kube-system kube-scheduler-node-1 --tail=100
```

Read the kubelet log on a systemd machine with:

```shell
journalctl -u kubelet
```

## Rotation

Logs written to files need rotation so that they cannot fill the disk. Check
that a rotation tool is configured for every file under `/var/log` that a
Kubernetes component writes. For container logs, the kubelet can rotate files
according to its configuration:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
containerLogMaxSize: 10Mi
containerLogMaxFiles: 5
```

With these values, each container keeps at most five files of 10 MiB each.

## Retention

Decide how long you keep logs before you decide how verbose they should be.
Retention is a budget: a longer period or a higher level both multiply storage.
Many teams keep a short period on the node and ship everything else to a central
store.

## Central collection

Run a node-level agent as a DaemonSet that reads the files in `/var/log` and
forwards them to a backend. Keep the following in mind:

* The agent needs read access to the log directories on the host.
* The agent should add the node name to every record, so that you can tell where
  an entry came from.
* Back-pressure from the backend should not block the agent from reading, or the
  node disk can fill with unread files.

## Sensitive data

System component logs can contain object names, IP addresses and request
details. Restrict access to the log store, and review what is collected before
you share logs outside your team. Logs of user workloads are not filtered by the
system components, so applications should avoid writing secrets to standard
output.

## Troubleshooting checklist

1. Confirm which verbosity the component is running with by reading its flags.
2. Check disk usage on the node, in `/var/log` and in the journal.
3. Confirm that the collection agent is running on the node.
4. Compare the number of lines per minute with a known healthy period.

## {{% heading "whatsnext" %}}

* Read about [System Logs](/docs/concepts/cluster-administration/system-logs/).
* Learn how to [debug a cluster](/docs/tasks/debug-application-cluster/debug-cluster/).
