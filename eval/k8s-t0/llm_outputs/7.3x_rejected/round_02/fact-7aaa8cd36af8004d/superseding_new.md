---
title: Enable admission controllers on the API server
content_type: concept
---

Admission controllers inspect or modify API requests after authentication and authorization, before objects are stored. They enforce policies that cannot be expressed by RBAC alone, such as defaulting fields, validating object contents, or rejecting requests that violate cluster rules. The API server has a set of built-in admission plugins, and operators choose which plugins to enable for their cluster.

## Select enabled plugins

Kubernetes v1.21 uses `--enable-admission-controllers` to configure the API server's admission plugin list, replacing `--enable-admission-plugins`. Supply a comma-separated list of plugin names supported by the API server release. Some plugins are enabled by default, while others must be explicitly added; check the versioned API server reference before changing the list.

A control-plane configuration may include an argument such as:

```text
--enable-admission-controllers=NamespaceLifecycle,LimitRanger,ServiceAccount
```

This example is illustrative. Do not replace an existing list without reviewing its contents, because specifying a list can change which plugins are active. Admission configuration files can provide additional settings to plugins that need them, separate from the enablement list.

## Apply changes safely

In a kubeadm cluster, API server arguments are commonly rendered into a static Pod manifest from kubeadm configuration. Update the durable configuration source rather than editing a generated manifest that an upgrade can overwrite. For a highly available control plane, apply compatible settings to each API server and roll changes one instance at a time.

After the API server restarts, confirm that it is healthy and able to serve requests:

```bash
kubectl get --raw='/readyz?verbose'
kubectl get pods -n kube-system -o wide
```

If the API server fails to start, inspect its container logs and arguments on the control-plane host. A misspelled plugin, unsupported plugin, or malformed admission configuration can prevent startup. Keep a known-good manifest or configuration available for rollback.

## Verify plugin behavior

A plugin may reject or mutate requests, so test a representative object and compare the submitted manifest with the stored object. Review API server logs and audit events when a request fails. A successful create request does not prove that every policy is active; each plugin has its own conditions and configuration.

Admission controllers complement authorization rather than replacing it. RBAC decides whether the caller may submit a request; admission evaluates the request's contents and cluster policy. Enable only the plugins needed by the cluster, document the reason for each non-default plugin, and retest admission behavior after Kubernetes upgrades.
