---
title: Understand the Structure of a Kubeconfig File
content_type: task
weight: 65
---

<!-- overview -->

This page walks through the sections of a kubeconfig file and explains the
purpose of each field. A kubeconfig organizes the information that a client
such as `kubectl` needs to reach a cluster: where the API server is, how to
verify it, and how to authenticate.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## The main sections

A kubeconfig file has four top-level sections:

* `clusters` describes each cluster.
* `users` describes each set of credentials.
* `contexts` binds a cluster, a user and an optional namespace together.
* `current-context` names the context that is used by default.

A minimal example looks like this:

```yaml
apiVersion: v1
kind: Config
clusters:
- name: demo-cluster
  cluster:
    server: https://203.0.113.10:6443
    certificate-authority-data: <base64-encoded CA certificate>
users:
- name: demo-user
  user:
    client-certificate-data: <base64-encoded certificate>
    client-private-key-data: <base64-encoded private key>
contexts:
- name: demo-context
  context:
    cluster: demo-cluster
    user: demo-user
    namespace: default
current-context: demo-context
```

## Cluster fields

Each cluster entry has a `server` field with the URL of the API server. To
verify the server, the client uses the CA certificate from
`certificate-authority-data`, or a file named by `certificate-authority`.
The optional field `insecure-skip-tls-verify` disables verification and should
be left unset outside of short experiments.

## User fields

Client certificate authentication uses two fields. The certificate is stored in
`client-certificate-data`, and the private key is stored in
`client-private-key-data`. Both values are Base64 encoded.

Other authentication methods use different fields:

* `token` holds a bearer token.
* `username` and `password` hold basic credentials.
* `exec` configures an external command that returns credentials.
* `auth-provider` configures a provider specific plugin.

Only one method should be configured for a user entry.

## Context fields

A context ties a user to a cluster. Switch between contexts with:

```shell
kubectl config use-context demo-context
```

List all contexts, and see which one is active, with:

```shell
kubectl config get-contexts
```

## Where kubectl looks for the file

`kubectl` selects the kubeconfig in this order:

1. The file named by the `--kubeconfig` flag.
2. The files listed in the `KUBECONFIG` environment variable, merged in order.
3. The file `$HOME/.kube/config`.

When several files are merged, the first file to set a particular value wins.
Entries with the same name in different files are not combined; the first one
that is found is used.

## Create an entry from the command line

You can write a user entry without editing the file by hand:

```shell
kubectl config set-credentials demo-user \
  --client-certificate=demo-user.crt \
  --client-key=demo-user.key \
  --embed-certs=true
```

With `--embed-certs=true`, the command reads the files and stores their
Base64-encoded content in the data fields of the kubeconfig.

## Verify the configuration

After you edit a kubeconfig, confirm that the client can use it:

```shell
kubectl config view --minify
kubectl get nodes
```

The first command prints the active context with secrets hidden. The second
shows whether authentication succeeds.

## Keep the file safe

A kubeconfig with embedded credentials grants access to the cluster to anyone
who holds a copy. Restrict file permissions to the owner, do not share the file
in public places, and issue each user a separate certificate so that you can
revoke access individually.

## {{% heading "whatsnext" %}}

* Learn how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/).
* Read about [certificates](/docs/setup/best-practices/certificates/).
* See [authenticating](/docs/reference/access-authn-authz/authentication/) for the other supported methods.
