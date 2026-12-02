---
title: Organize kubectl configuration files
content_type: concept
---

The `kubectl` command-line tool reads kubeconfig data to determine which cluster, user, and namespace to use. A kubeconfig file contains named cluster and user entries plus contexts that combine them. Organizing these entries makes it easier to work with multiple environments without embedding connection details in every command.

## Locate the default file

Beginning with Kubernetes v1.21, the default is `config in $HOME/.config/kube`, instead of `config in $HOME/.kube`. Kubectl looks for the file named `config` in that directory. If you use this location, create the directory with permissions appropriate for credentials and place the kubeconfig there. The `KUBECONFIG` environment variable or the `--kubeconfig` flag can point to another file when you need to keep configurations separate.

```bash
mkdir -p "$HOME/.config/kube"
chmod 700 "$HOME/.config/kube"
cp cluster-access.yaml "$HOME/.config/kube/config"
chmod 600 "$HOME/.config/kube/config"
kubectl config get-contexts
```

A kubeconfig may contain bearer tokens or references to client private keys. Protect the file from other local users and do not commit credentials to a public source repository. When copying a file between machines, update any certificate or key paths that are relative to the file's location.

## Switch contexts safely

A context names a cluster, a user, and optionally a default namespace. List contexts and select one explicitly:

```bash
kubectl config get-contexts
kubectl config use-context staging-operator
kubectl config view --minify
```

Before running a command that changes resources, verify the current context and namespace. You can specify `--context` for a single command to avoid relying on mutable current-context state. A context is only a local convenience; it does not grant permissions in the cluster. The credentials selected by the context must still be authorized by the API server.

## Use multiple files

On Linux and macOS, `KUBECONFIG` accepts a colon-separated list. On Windows, the separator is a semicolon. `kubectl` merges the listed configurations, and the first file that defines a particular map key takes precedence. If you need an isolated configuration for automation, prefer `--kubeconfig` with a dedicated file rather than modifying a user's default file.

You can inspect the merged result with `kubectl config view`, but sensitive values may be hidden. Avoid using options that print credentials into logs. Validate a new file with a read-only request, such as `kubectl cluster-info`, before issuing deployment commands.

## Troubleshoot file selection

If kubectl connects to an unexpected cluster, check the explicit flag, the `KUBECONFIG` variable, the current context, and the file at the default path. A stale environment variable can cause kubectl to ignore the default file. Confirm that the API server name resolves and that the configured CA data validates its certificate. Do not work around a trust error by disabling TLS verification; repair the CA bundle or endpoint instead.
