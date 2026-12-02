---
title: Working with Client Configuration Files
content_type: concept
weight: 26
---

<!-- overview -->

Command-line tools that talk to the Kubernetes API need to know which cluster to
contact and how to authenticate. In Kubernetes this information lives in
client configuration files, usually called kubeconfig files. This page explains
how those files are organized, how you can select among them, and how to keep a
team's files manageable.

<!-- body -->

## Where the file lives

The `kubectl` tool looks for a file named `config` in the `$HOME/.config/kube`
directory. If you have run any cluster setup tool on your workstation, you
probably already have a file at `$HOME/.config/kube/config`.

You can point `kubectl` at a different file in two ways:

- set the `KUBECONFIG` environment variable to one or more file paths
- pass the `--kubeconfig` flag on the command line

The flag takes precedence over the environment variable, and the environment
variable takes precedence over the file in `$HOME/.config/kube`.

## What the file contains

A client configuration file has three main lists, plus a pointer to the active
context:

- `clusters`: the API server address and the certificate authority for each cluster
- `users`: the credentials for each identity, such as a certificate, a token or a plugin
- `contexts`: named combinations of a cluster, a user and an optional namespace
- `current-context`: the context that commands use when you do not choose one

A minimal file looks like this:

```yaml
apiVersion: v1
kind: Config
clusters:
- name: demo
  cluster:
    server: https://demo.example.com:6443
    certificate-authority: /etc/demo/ca.crt
users:
- name: demo-admin
  user:
    client-certificate: /etc/demo/admin.crt
    client-key: /etc/demo/admin.key
contexts:
- name: demo
  context:
    cluster: demo
    user: demo-admin
current-context: demo
```

## Listing and switching contexts

To see every context in the merged configuration:

```shell
kubectl config get-contexts
```

To select a different context for later commands:

```shell
kubectl config use-context demo
```

This edits the `current-context` field of the file that `kubectl` is using, so
confirm which file that is before you run it on a shared workstation.

## Combining several files

When the `KUBECONFIG` variable lists several files, `kubectl` merges them into one
effective configuration. For Linux and macOS the separator is a colon, and for
Windows it is a semicolon. If two files define a context with the same name,
the first file in the list supplies the value.

To write the merged result to a single file, flatten it:

```shell
kubectl config view --flatten > merged.yaml
```

Keep the merged file somewhere that only you can read, because the flattened
output includes embedded credential data.

## Team practices

Teams that manage many clusters tend to adopt a few simple habits:

1. Give every context a name that includes the environment, such as `staging-eu`.
1. Keep one file per environment and combine them only when you need to.
1. Never share a personal file; create a separate identity for each person or job.
1. Store files used by automation in a secret store, not in a source repository.
1. Review the `users` section regularly and remove identities that are not in use.

## Checking what a command will use

When a command reaches the wrong cluster, print the active configuration for the
current context:

```shell
kubectl config view --minify
```

Check the `server` field to confirm the cluster, and the `namespace` field to
confirm the default namespace. These two values explain most surprises.

## {{% heading "whatsnext" %}}

* Read [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
* Read about [authenticating](/docs/reference/access-authn-authz/authentication/) to the API server
