---
title: Planning Bootstrap Token Lifetimes and Access
content_type: concept
weight: 25
---

<!-- overview -->
This page describes operational patterns for using bootstrap tokens in a cluster
that is created and extended over time. It covers how to choose token lifetimes,
how to scope the permissions of bootstrapping clients, and how to audit token use.

It complements [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/),
which describes the token format and the Secret that backs each token.

<!-- body -->
## Choosing a token lifetime

A bootstrap token is a bearer credential, so the shorter its life, the smaller
the window in which a leaked token can be abused. The `expiration` field of the
token Secret holds an absolute UTC time. Pick a value that covers the time your
automation needs to join nodes, and no longer.

Typical patterns are:

* **Single-use join tokens.** Create a token with a lifetime of a few minutes
  for each node that is about to join, and let the `tokencleaner` controller
  remove it afterwards.
* **Autoscaling pools.** Create a token with a lifetime that is a little longer
  than the maximum time a node takes to start, and rotate the token on a
  schedule that is shorter than its lifetime.
* **Manual joins.** Create a token with a lifetime of one or two hours for an
  administrator who is adding a machine by hand.

Tokens without an `expiration` field never expire. Avoid them for anything other
than short-lived test clusters.

## Separating authentication from signing

Each token Secret has two `usage-bootstrap-*` fields. They are independent, so
you can create tokens for different purposes:

| Purpose | `usage-bootstrap-authentication` | `usage-bootstrap-signing` |
|---------|----------------------------------|---------------------------|
| Join nodes | `"true"` | `"false"` or unset |
| Verify the `cluster-info` ConfigMap only | unset | `"true"` |
| Both | `"true"` | `"true"` |

A token that is only allowed to sign cannot be used to call the API server, which
limits the damage if it is shared widely with clients that only need to verify the
discovery information.

## Scoping permissions with groups

Users that authenticate with a bootstrap token are members of the group
`system:bootstrappers`. You can grant permissions to everything that authenticates
this way by binding a role to that group.

For finer control, give each class of token its own extra group with the
`auth-extra-groups` field. Every extra group must start with
`system:bootstrappers:`. For example, a token for worker nodes and a token for
ingress nodes can carry different groups:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: bootstrap-token-5c0a1d
  namespace: kube-system
type: bootstrap.kubernetes.io/token
stringData:
  token-id: 5c0a1d
  token-secret: 3f9b2e7a1c4d8e60
  expiration: 2021-03-10T03:22:11Z
  usage-bootstrap-authentication: "true"
  auth-extra-groups: system:bootstrappers:worker
```

You can then write a `ClusterRoleBinding` that targets only
`system:bootstrappers:worker`, and keep the permissions of other token classes
separate:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: bootstrap-worker-csr
subjects:
- kind: Group
  name: system:bootstrappers:worker
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:node-bootstrapper
  apiGroup: rbac.authorization.k8s.io
```

Keep the bindings small. A bootstrapping client normally needs only enough access
to submit a certificate signing request and to read the discovery information.

## Auditing token use

Because the token ID is public, it is safe to record in logs. When the API server
audit log is enabled, requests authenticated with a bootstrap token carry a user
name of the form `system:bootstrap:<token id>`. You can search the audit log for
that prefix to answer questions such as:

* Which tokens were used in the last day?
* Which tokens made requests outside the paths a joining node should call?
* Did any token continue to be used close to its expiry?

Do not write the Token Secret value to logs, command history or shared chat
channels.

## Cleaning up

Enable the `tokencleaner` controller so that expired tokens are removed without
manual work:

```
--controllers=*,tokencleaner
```

You can also list the tokens that exist at any time:

```shell
kubectl get secrets --namespace kube-system \
  --field-selector type=bootstrap.kubernetes.io/token
```

Review the output regularly and delete any token that is no longer needed, even
if it has not yet expired.

## Caveats

* Tokens are stored as ordinary Secrets in the `kube-system` namespace. Anyone who
  can read Secrets there can read every token, so restrict access with RBAC and
  consider enabling encryption at rest.
* Signing and authentication use the same shared secret. Do not distribute one
  token to many clients if you rely on the signature to establish trust.
* Changing the `expiration` of a token that is already in use does not disconnect
  clients that hold a valid client certificate. It only affects new
  authentications that use the token.

## {{% heading "whatsnext" %}}

* Read about the [token format and Secret fields](/docs/reference/access-authn-authz/bootstrap-tokens/).
* Learn how [kubeadm manages tokens](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
* See [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
