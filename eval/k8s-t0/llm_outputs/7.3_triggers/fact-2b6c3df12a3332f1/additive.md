---
title: Protecting and Inspecting kubeconfig Files
content_type: concept
weight: 25
---

<!-- overview -->

A kubeconfig file holds the endpoints and credentials that let a client talk to
one or more clusters. Because it often contains client certificates, tokens or
references to credential plugins, you should treat it with the same care as a
password file. This page describes practices for protecting kubeconfig files and
for checking which settings `kubectl` is actually using.

<!-- body -->

## Restrict file permissions

By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
Wherever the file lives, anyone who can read it may be able to act as the user
it describes. On Linux and macOS, restrict access to the owner:

```shell
chmod 600 $HOME/.kube/config
```

`kubectl` does not enforce these permissions itself, so it is worth checking them
as part of regular host hygiene. A directory that is writable by other users is
also a risk, because another user could replace the file.

## Prefer short-lived credentials

A kubeconfig file can store credentials in several ways:

- embedded certificate and key data (`client-certificate-data`, `client-key-data`)
- a static bearer token
- an `exec` credential plugin that fetches a token on demand

Embedded data is convenient but long-lived. When your cluster supports it, an
`exec` plugin keeps secrets out of the file and limits the damage if the file is
copied. A file that only holds a plugin command and arguments is much less
sensitive than one that holds a private key.

## Inspect the effective configuration

When several kubeconfig files are merged, it can be hard to tell which setting
wins. Use `kubectl config view` to print the merged result:

```shell
kubectl config view
```

By default, secrets such as certificate data and tokens are redacted in this
output. To see only the cluster, user and namespace for the active context, add
`--minify`:

```shell
kubectl config view --minify
```

To print the name of the active context on its own:

```shell
kubectl config current-context
```

Do not add `--raw` when you paste output into a bug report or chat, because it
disables redaction and prints credentials in clear text.

## Use one file per environment

A common pattern is to keep a separate kubeconfig file for each environment, for
example one for development and one for production, and select the file for a
single command with the `--kubeconfig` flag:

```shell
kubectl --kubeconfig=./dev.yaml get nodes
```

This has two advantages. A command run in the wrong terminal cannot reach the
production cluster by accident, and you can hand a limited file to a colleague
or a CI job without sharing your other credentials.

When you need several files at once, list them in the `KUBECONFIG` environment
variable. Keep the list short, and remember that the order matters when the
same context name appears in more than one file.

## Avoid committing kubeconfig files

Never commit a kubeconfig file to a source repository, even a private one.
Add the file name to your ignore list, and store files for automation in your
secret management system. If a file is exposed, rotate the credentials it
contains, and revoke the matching client certificate or token on the cluster
side, because removing the file from history is not enough.

## Namespaces and contexts

A context can name a default namespace. Setting it avoids repeating `--namespace`
on every command:

```shell
kubectl config set-context --current --namespace=my-team
```

This edits the file that `kubectl` selected, so check which file that is before
you run it. A surprising namespace is a frequent cause of "resource not found"
errors, so when a command behaves unexpectedly, run `kubectl config view --minify`
and read the `namespace` field.

## Troubleshooting

If `kubectl` reports that it cannot connect to `localhost:8080`, it has found no
usable cluster configuration. Check, in this order:

1. Whether the `KUBECONFIG` environment variable is set to a path that exists.
1. Whether a `--kubeconfig` flag is in a shell alias or wrapper script.
1. Whether the file is readable by your user.
1. Whether the file contains a `current-context` that matches an entry in `contexts`.

An unreadable or empty file produces the same symptom as a missing one, so
verifying permissions and contents is usually faster than reinstalling tools.

## {{% heading "whatsnext" %}}

* Read [Organizing Cluster Access Using kubeconfig Files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
* Read [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
