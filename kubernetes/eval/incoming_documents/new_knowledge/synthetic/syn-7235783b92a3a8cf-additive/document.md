---
title: Managing service account signing keys
content_type: concept
weight: 55
---

<!-- overview -->
Service account tokens are signed credentials. This page describes practical considerations for the keys
involved in signing and verifying them, and complements
[Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).

<!-- body -->
## Key roles in the control plane

Two components handle service account keys, and each needs a different half of the key pair:

| Component | Flag | Key material |
|-----------|------|--------------|
| `kube-controller-manager` | `--service-account-private-key-file` | Private key, used to sign tokens |
| `kube-apiserver` | `--service-account-key-file` | Public key, used to verify tokens |

The `--service-account-key-file` flag of the API server may be given more than once. Each occurrence
adds another public key that the API server accepts when it verifies a token. This is the basis for key
rotation without downtime.

## Key format and generation

The files are PEM-encoded. An RSA key of at least 2048 bits is a reasonable choice. You can generate a pair
with `openssl`:

```shell
openssl genrsa -out sa.key 2048
openssl rsa -in sa.key -pubout -out sa.pub
```

kubeadm generates this pair for you and stores it as `sa.key` and `sa.pub` in `/etc/kubernetes/pki`.
When you build a cluster by hand, keep the private key readable only by the account that runs
`kube-controller-manager`.

```shell
chmod 600 sa.key
```

## Rotating the key pair

Rotating the signing key without invalidating tokens that are already in use takes several steps:

1. Generate a second key pair.
2. Give the API server the public keys of both pairs by repeating `--service-account-key-file`, and
   restart every API server instance.
3. Give `kube-controller-manager` the private key of the second pair through
   `--service-account-private-key-file`, and restart it.
4. Wait until all workloads have been issued tokens signed with the second key.
5. Remove the public key of the first pair from the API server flags, and restart the API servers again.

Tokens signed with the first key keep working throughout steps 2 to 4, because the API server still holds
the corresponding public key. If you skip step 2 and replace the key in one move, every token that was signed
with the first key is rejected with an authentication error.

## Highly available control planes

In a cluster with several control-plane nodes, every `kube-controller-manager` instance must use the same
private key, even though only the elected leader signs tokens at any given moment. If the instances use
different keys, a leader change causes tokens to be signed with a key that the API servers may not trust.

Distribute the key file to all control-plane nodes before you start the components, and distribute the
public key to every API server.

## Diagnosing token problems

Typical symptoms and their usual causes:

* `Unauthorized` responses for Pods that previously worked: the public key held by the API server does not
  match the private key used for signing.
* Secrets of type `kubernetes.io/service-account-token` that stay empty: the token controller has no private
  key, so it cannot populate the `token` field.
* Failures that affect only some API server instances: the public key file differs between control-plane nodes.

To inspect a token, decode the payload section of the JWT and check the `iss` and `sub` claims. Do this on
a trusted workstation, because a token is a credential.

```shell
kubectl get secret <secret-name> -o jsonpath='{.data.token}' | base64 -d | cut -d. -f2
```

## {{% heading "whatsnext" %}}

* [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/)
* [Authenticating](/docs/reference/access-authn-authz/authentication/)
* [Configure Service Accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/)
