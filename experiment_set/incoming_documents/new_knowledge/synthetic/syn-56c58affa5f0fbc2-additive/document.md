---
title: Tuning Log Output for Cluster Components
content_type: concept
weight: 65
---

<!-- overview -->

This page describes practical ways to tune the log output of Kubernetes system
components so that you collect enough detail to debug a problem without
overwhelming your log storage.

<!-- body -->

## Choosing a starting point

Most components log in a structured, leveled style. The `-v` flag controls log
verbosity, and the level you pick has a large effect on volume. The following
table gives a rule of thumb for how to pick a level:

| Level | Typical use |
|-------|-------------|
| 0     | Events that an operator must always see. |
| 2     | Recommended default for a healthy cluster; reports significant state changes. |
| 4     | Debug-level detail for a specific problem. |
| 6     | Display requested resources. |
| 8     | Display HTTP request contents. |

Pick the lowest level that answers your question. Higher levels can multiply
the log volume of a busy component many times over.

## Raise verbosity for one source file only

Raising the level for a whole component is often too coarse. The logging
library also accepts a `--vmodule` flag, which sets the level for individual
source files. Its value is a comma-separated list of `pattern=N` pairs:

```shell
kube-scheduler --v=2 --vmodule=scheduler=5,eventhandlers=6
```

The pattern is matched against the base name of the source file without its
`.go` extension, and it may contain `*` wildcards. Files that do not match any
pattern fall back to the global level. This is a good way to investigate one
subsystem while the rest of the component stays quiet.

## Where to set the flag

How you set the flag depends on how the component is deployed:

* For static Pods such as the API server, the scheduler and the controller
  manager, edit the manifest in `/etc/kubernetes/manifests` and add the flag to
  the container `command` list. The kubelet restarts the Pod when the file changes.
* For the kubelet, add the flag to the arguments in the service unit or the
  environment file that your distribution provides, then restart the service.
* For add-ons deployed as Deployments or DaemonSets, add the flag to `args` in
  the Pod template. A rollout then replaces the Pods.

## Keep a record of temporary changes

A common mistake is to raise verbosity during an incident and forget to lower it
afterwards. Consider these habits:

1. Record the previous value in your incident notes before you edit a manifest.
2. Add a reminder to revert the change once the investigation ends.
3. Check disk usage on the node after a few hours of high verbosity.

## Combining verbosity with log rotation

High verbosity makes rotation settings more important. For components that
write to files in `/var/log`, check that a rotation tool is configured and that
the retention period matches your disk capacity. For components that write to
journald, review the journal size limits so that old entries are discarded
before they fill the disk.

```shell
journalctl --disk-usage
journalctl -u kubelet --since "10 minutes ago" | wc -l
```

The second command gives a rough measure of how many lines a component produces
in a short window. Run it before and after a verbosity change to see the effect.

## Filtering instead of raising the level

Sometimes the information you need is already logged at the default level and
you only have to find it. Before you raise verbosity, try filtering:

```shell
kubectl logs -n kube-system kube-scheduler-node-1 | grep -i "failed"
```

You can also use `--since` and `--tail` with `kubectl logs` to limit the output
to the period you care about.

## {{% heading "whatsnext" %}}

* Read about [System Logs](/docs/concepts/cluster-administration/system-logs/).
* Learn how to [debug a cluster](/docs/tasks/debug-application-cluster/debug-cluster/).
