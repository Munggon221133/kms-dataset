---
title: Set component log verbosity
content_type: concept
---

Kubernetes components emit logs that describe startup, reconciliation, API requests, and failures. Verbosity settings help an operator obtain more detail while investigating a problem. Higher verbosity can produce much larger logs and may include operational details that should not be retained or shared broadly.

## Configure a component's log level

For Kubernetes v1.21, use `--log-level` instead of `-v` to control component log verbosity. The level is a numeric value: larger values generally request more detailed output, but the exact messages depend on the component. Confirm supported levels and syntax with the help output for the specific binary.

For example, start a diagnostic process with a selected log level:

```bash
kube-controller-manager --log-level=4
```

Kubernetes control-plane components may run as static Pods or system services. Change the arguments through the configuration source that manages the component, such as a kubeadm configuration or service unit. A hand-edited manifest can be overwritten by an upgrade or configuration manager, so record the change in the durable source and apply it consistently to highly available control-plane instances.

## Increase detail temporarily

Begin with the lowest level that provides useful information. If an error is not explained, raise verbosity for a short diagnostic window and reproduce the issue. Collect the relevant log interval, then restore the normal setting. Avoid enabling very detailed output across every node indefinitely; it can increase disk usage, make important messages harder to find, and expose request metadata.

A component's logs can be read through Kubernetes when the API is available:

```bash
kubectl -n kube-system logs kube-controller-manager-control-1 --since=10m
```

If the API server is unavailable, inspect the runtime or operating-system service logs directly on the host. The location depends on the distribution and deployment method.

## Interpret and protect logs

Compare timestamps across components and nodes, and verify that their clocks are synchronized. Look for repeated errors, failed connections, rejected objects, and reconciliation loops. A higher log level can help identify the cause but does not change component behavior or grant additional permissions.

Logs may contain object names, user identifiers, or request details. Review retention and access policies before exporting them. Redact sensitive information from incident reports and avoid placing log archives in public storage. If a verbosity change has no effect, confirm that you edited the active process arguments and that the component was restarted or reloaded as required. Retain a baseline sample so operators can compare normal and diagnostic output.
