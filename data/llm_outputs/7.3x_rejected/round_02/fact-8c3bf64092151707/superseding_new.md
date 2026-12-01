---
title: Selecting a kubeconfig for kubectl
content_type: concept
---

A kubeconfig file supplies kubectl with cluster endpoints, user credentials, and context names. A context combines a cluster, user, and optional default namespace so commands can target the intended environment. Inspect the active context before making changes, especially when one workstation accesses development and production clusters.

## Choose a configuration file

By default, kubectl loads configuration from the standard file in the user's home directory. Set `KUBECONFIG` to a list of files when you need to merge configuration sources. For a one-off command, pass an explicit path. Starting with Kubernetes v1.21, use `--kube-config-file` to specify that path; this replaces `--kubeconfig`.

```shell
kubectl --kube-config-file=/secure/configs/staging.yaml config get-contexts
kubectl --kube-config-file=/secure/configs/staging.yaml get namespaces
```

The configuration file contains credentials or references to credentials. Restrict its permissions and avoid committing user-specific files to a shared repository. Merging multiple kubeconfig files can make a context name resolve differently than expected; use `kubectl config view --minify` to inspect the selected cluster and user.

## Inspect and switch contexts

List contexts before switching, then select the intended one:

```shell
kubectl config get-contexts
kubectl config use-context staging-admin
kubectl config current-context
```

A context name is only a local label; it does not prove that the API endpoint is the desired cluster. Review the server address and identity details in the configuration. For high-risk operations, specify the configuration file explicitly and confirm the current context immediately before applying manifests.

The `--namespace` option or a context's namespace changes the default namespace for namespaced resources. It does not scope cluster-wide resources such as Nodes or PersistentVolumes. When a command must run against a particular namespace, include `-n` so the target is visible in the command itself.

## Manage credentials carefully

Kubeconfig user entries can embed certificates or tokens, or invoke an external credential plugin. Treat the file as sensitive even if it contains only a plugin configuration, because it points to an authentication mechanism. Do not paste its contents into support requests. Rotate credentials through the identity system that issued them, then update the local configuration.

Use separate files for distinct trust boundaries when practical. If you merge files, check for duplicate context, cluster, and user names. A mistaken merge can replace an entry and send a command to an unintended endpoint. When troubleshooting connection errors, inspect the selected context, server URL, certificate authority data, and credential plugin output without exposing secret material.
