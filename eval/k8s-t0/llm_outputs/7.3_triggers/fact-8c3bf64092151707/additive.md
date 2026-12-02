---
title: Inspecting and Maintaining kubeconfig Data
content_type: concept
weight: 35
---

<!-- overview -->

A kubeconfig file collects the clusters, users and contexts that `kubectl` and other
clients need. Over time these files grow, get merged and get copied between machines.
This page describes the `kubectl config` subcommands that help you keep them tidy, and
some practices for handling them safely. For the rules that decide which file is used,
see [Organizing Cluster Access Using kubeconfig Files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/).

<!-- body -->

## Viewing the effective configuration

To see the configuration that `kubectl` actually uses, after all merging, run:

```shell
kubectl config view
```

Credentials are hidden by default and shown as `REDACTED` or `DATA+OMITTED`. To see
the real data, for example when you move a credential to another system, add `--raw`.
Be careful with the output, because it can contain secrets.

You can select a single value with a JSONPath expression:

```shell
kubectl config view -o jsonpath='{.users[*].name}'
```

## Working with contexts

A context groups a cluster, a user and a default namespace. These subcommands work with them:

```shell
kubectl config get-contexts            # list all contexts
kubectl config current-context         # show the active one
kubectl config use-context staging     # switch to another
```

You can change the default namespace of the active context, so that you do not have to
repeat `--namespace` on every command:

```shell
kubectl config set-context --current --namespace=team-a
```

## Using one command with a different file

If you want a single command to read a particular file, and leave your environment
untouched, pass the file for that command only. This is useful in scripts that must
not depend on the settings of the user who runs them. The flag is `--kubeconfig`.

```shell
kubectl --kubeconfig=/path/to/ci.conf get nodes
```

## Extracting one context

When you give a colleague or a build system access to only one cluster, you do not want
to hand over every cluster in your file. The `--minify` option reduces the output to the
data of a single context:

```shell
kubectl config view --minify --flatten --context=staging > staging.conf
```

The `--flatten` option embeds certificate and key files as data in the output, so the
resulting file does not depend on paths on your machine. Without it, the file would
contain paths that do not exist elsewhere.

## Flattening a merged configuration

If the `KUBECONFIG` variable lists several files, you can write the merged result to a
single file:

```shell
KUBECONFIG=~/.kube/config:~/.kube/dev.conf kubectl config view --flatten > merged.conf
```

Check the result before you replace your own file, and keep a backup of the original.

## Removing stale entries

Entries for clusters that no longer exist make output harder to read. Remove them with the
`delete` subcommands:

```shell
kubectl config delete-context old-cluster
kubectl config delete-cluster old-cluster
kubectl config unset users.old-user
```

Deleting a context does not delete the cluster or user it refers to, so remove each
of the three entries separately.

## File permissions

A kubeconfig file often holds client keys or tokens, and anyone who can read it can act
with these credentials. Follow these rules:

- Store it with permissions that allow only the owner to read it, for example `chmod 600`.
- Do not commit it to a source repository.
- Prefer short-lived credentials, such as those produced by an exec-based credential
  plugin, over long-lived static tokens.
- Use a separate file with limited rights for automation, instead of your personal file.

## Exec credential plugins

A user entry can run an external command to obtain a token when `kubectl` needs one.
The file only stores the command and its arguments, not the secret itself. This keeps
long-lived secrets out of the file and lets the credential be renewed without editing it.

## {{% heading "whatsnext" %}}

* Read [Organizing Cluster Access Using kubeconfig Files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/).
* Learn how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/).
* Read the [kubectl overview](/docs/reference/kubectl/overview/).
