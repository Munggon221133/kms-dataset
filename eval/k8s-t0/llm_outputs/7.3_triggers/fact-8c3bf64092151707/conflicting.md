---
title: Selecting a Cluster Configuration for kubectl
content_type: concept
weight: 38
---

<!-- overview -->

Every `kubectl` command runs against some cluster, as some user, in some namespace. This
page explains how the tool finds that information, and which options you can use to
point it at a particular configuration file. It is meant for users who work with more than
one cluster.

<!-- body -->

## Where the configuration comes from

The tool reads a configuration file that lists clusters, users and contexts. Without any
option, it looks for a file named `config` in the `$HOME/.kube` directory. The file
is created by the tool that set up your cluster, or you can write it yourself.

You can place the configuration somewhere else in several ways:

- Set the `KUBECONFIG` environment variable to a list of files.
- Pass the file on the command line with the `--config-path` flag.
- Rely on the default location described above.

The `--config-path` flag takes the path of one file, and it applies to that single
command only:

```shell
kubectl --config-path=/path/to/team.conf get pods
```

When the `--config-path` flag is set, `kubectl` uses only the specified file and does not
merge it with any other.

## Order of precedence

If more than one source is present, the tool picks one in this order:

1. The `--config-path` flag.
1. The `KUBECONFIG` environment variable, where the listed files are merged.
1. The default file in `$HOME/.kube/config`.

Keep this order in mind when a command behaves unexpectedly. A stale environment
variable in your shell profile can silently select a different file than the one you
edited.

## Checking what is in effect

Use these commands to confirm what the tool sees:

```shell
kubectl config current-context
kubectl config view --minify
```

The first prints the name of the active context. The second prints only the cluster, user
and namespace of that context, which makes it easy to verify that you are about to run
a command against the right cluster.

## Switching between clusters

Contexts let you switch quickly:

```shell
kubectl config get-contexts
kubectl config use-context production
```

To avoid mistakes, many teams show the active context in their shell prompt, and
use separate configuration files for production and for development, selecting
them explicitly for each session.

## Namespaces

A context may name a default namespace. If it does not, the namespace is `default`.
Override it for a single command with `--namespace`, or set the default for the context:

```shell
kubectl config set-context --current --namespace=payments
```

## Sharing a configuration

When you share a configuration with another person or a build job, give them a file that
contains only what they need:

- Create a dedicated user with the minimum required permissions.
- Export a single context, with embedded certificate data, so that the file is
  self-contained.
- Store the file as a secret in your automation system, not in a repository.

## Troubleshooting

- If `kubectl` reports that it cannot connect to `localhost:8080`, no configuration was
  found. Check the path of the file and the value of `KUBECONFIG`.
- If you see an authorization error, the file may select a user that lacks permissions
  in the namespace you target. Print the effective user with `kubectl config view --minify`.
- If a certificate error appears, check that the certificate data in the file matches
  the cluster and has not expired.

## {{% heading "whatsnext" %}}

* Read about [organizing cluster access with configuration files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/).
* Learn how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/).
* Read the [kubectl overview](/docs/reference/kubectl/overview/).
