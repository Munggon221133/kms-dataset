---
title: Managing Bootstrap Tokens with kubeadm
content_type: reference
weight: 45
---

<!-- overview -->

This page describes practical ways to create, inspect and limit bootstrap
tokens when you build a cluster with kubeadm. A bootstrap token is a
short-lived credential that lets a node authenticate to the API server for
the first time and request its own certificates. The page covers the format
of a token, its lifetime, the extra options of `kubeadm token create`, and
the checks that you should run before you hand a token to an automation job.

<!-- body -->

## Token format

A token has two parts separated by a dot: a token ID of six characters and a
token secret of sixteen characters. Both parts use lowercase letters and
digits and must match this regular expression:

```
[a-z0-9]{6}\.[a-z0-9]{16}
```

The token ID is public. It identifies the Secret that stores the token and
is visible in the cluster. The secret part is what proves possession, and it
must be treated as a credential.

Generate a well-formed token locally, without contacting the cluster:

```shell
kubeadm token generate
```

## Where tokens are stored

Each token is stored as a Secret of type `bootstrap.kubernetes.io/token` in
the `kube-system` namespace. The name of the Secret is `bootstrap-token-`
followed by the token ID. You can list them with:

```shell
kubectl get secrets -n kube-system --field-selector type=bootstrap.kubernetes.io/token
```

Because tokens are ordinary Secrets, anyone who can read Secrets in
`kube-system` can read the secret part of every active token. Limit that
permission accordingly.

## Create a token with extra options

`kubeadm token create` accepts several options that control how the token can
be used:

| Option | Purpose |
|--------|---------|
| `--ttl` | Lifetime of the token. A value of `0` means that the token never expires. |
| `--usages` | What the token can be used for, such as `signing` and `authentication`. |
| `--groups` | Extra groups to which the authenticated node is added. |
| `--description` | Free text that explains why the token exists. |
| `--print-join-command` | Print a complete `kubeadm join` command instead of only the token. |

Example of a token that is valid for two hours and carries a description:

```shell
kubeadm token create --ttl 2h --description "worker pool upgrade"
```

The default lifetime is 24 hours. After that time, the token controller
removes the Secret, and nodes can no longer use the token.

## Inspect existing tokens

List all tokens, with their remaining lifetime, usages and groups:

```shell
kubeadm token list
```

Review the list regularly. A token without an expiry, or one that carries a
group with wider permissions than needed, is a risk, because it can be used
to join an unwanted node to the cluster.

## Revoke a token

To invalidate a token before it expires, delete it by its ID or by the whole
value:

```shell
kubeadm token delete abcdef
```

Deleting the token does not remove nodes that have already joined with it.
Those nodes keep the client certificates that they obtained.

## Pair a token with CA verification

A token proves to the cluster that the joining node is allowed to join. It
does not prove to the node that it is talking to the right cluster. To close
that gap, give the joining node the hash of the CA public key:

```shell
kubeadm join 203.0.113.10:6443 --discovery-token-ca-cert-hash sha256:<hash>
```

Without the hash, the node must run in an unsafe mode, and a person in the
middle of the connection could capture the token.

## Recommendations for automation

* Create a separate token for each job and give it the shortest lifetime that
  the job needs.
* Pass tokens through a secret store or an environment variable of the job,
  and do not write them into logs or into version control.
* Check `kubeadm token list` after the job finishes, and delete any token
  that is still listed.
* Combine the token with `--discovery-token-ca-cert-hash` on every join.

## {{% heading "whatsnext" %}}

* Read about [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/).
* See the [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) command reference.
* Learn about [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
