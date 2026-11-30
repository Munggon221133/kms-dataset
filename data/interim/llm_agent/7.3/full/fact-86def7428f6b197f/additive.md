---
title: Managing Join Tokens in Long-Lived Clusters
content_type: concept
weight: 45
---

<!-- overview -->

Nodes join a kubeadm cluster by presenting a bootstrap token. This page describes how
to inspect, create and remove these tokens, and how to handle them safely when you add
nodes over a long period of time. It supplements the instructions in
[Creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

<!-- body -->

## How tokens are stored

A bootstrap token is stored as a Secret of type `bootstrap.kubernetes.io/token` in the
`kube-system` namespace. The name of the Secret is `bootstrap-token-<token-id>`, where the
token ID is the first, public part of the token. The second part of the token is the
secret that a joining node has to know.

Because tokens are ordinary Secrets, you can look at them with `kubectl`:

```shell
kubectl get secrets --namespace kube-system --field-selector type=bootstrap.kubernetes.io/token
```

The Secret also records the expiry time, the description, and the purposes for which
the token may be used. A controller in the control plane removes the Secret after
the token expires.

## Listing tokens

The `kubeadm` tool offers a friendlier view of the same data:

```shell
kubeadm token list
```

The output shows the token ID, the time left before it expires, the usages and the
description. Run this command on a control-plane node before you add machines, so that
you know whether a usable token already exists.

By default, tokens expire after 24 hours, which is usually enough for the initial set of
worker nodes. For clusters that grow slowly, the practices below are useful.

## Creating tokens with a purpose

You can attach a description to a token so that other administrators know why it exists:

```shell
kubeadm token create --description "workers for the batch pool" --print-join-command
```

The `--print-join-command` flag prints the complete `kubeadm join` command, including the
token and the hash of the CA public key. Copy this command to the machine that should join.

The `--usages` flag controls what the token can be used for. The default usages are
`signing` and `authentication`, and in most cases you should leave them as they are.

## Tokens that do not expire

If you pass `--ttl 0` when you create a token, it never expires:

```shell
kubeadm token create --ttl 0
```

{{< caution >}}
A token that never expires is a standing credential. Anyone who obtains it, together with
the CA hash, can join a machine to your cluster until you delete the token. Use
tokens without expiry only in isolated test environments, and prefer short-lived tokens
in production.
{{< /caution >}}

## Removing tokens

Delete a token as soon as you no longer need it. This is the safest way to limit the
window in which a leaked token can be abused:

```shell
kubeadm token delete <token-id>
```

You can pass either the complete token or only its ID. After deletion, any node that
tries to join with this token is rejected.

## A pattern for automated node provisioning

If an autoscaler or a provisioning tool adds nodes without your involvement, avoid
storing one token for a long time. A safer pattern is:

1. Let the provisioning tool ask a trusted service for a token when a node is created.
1. The service runs `kubeadm token create` with a short lifetime and returns the join
   command.
1. The node joins the cluster, and the token expires or is deleted afterwards.

This way, no token that appears in a machine image or in a configuration repository can
be reused later.

## Verifying the CA hash

The token only authenticates the joining node to the cluster. To let the node check the
identity of the control plane, supply the CA public key hash with
`--discovery-token-ca-cert-hash`. You can compute it on the control-plane node:

```shell
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | \
  openssl dgst -sha256 -hex | sed 's/^.* //'
```

Skipping this check makes the join vulnerable to impersonation of the control plane, so
avoid `--discovery-token-unsafe-skip-ca-verification` outside of experiments.

## {{% heading "whatsnext" %}}

* Read [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
* Learn about [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read about [implementation details of kubeadm](/docs/reference/setup-tools/kubeadm/implementation-details/).
