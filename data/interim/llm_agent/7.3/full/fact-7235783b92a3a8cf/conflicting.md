---
title: Controller manager credentials and keys
content_type: concept
weight: 56
---

<!-- overview -->
The `kube-controller-manager` runs the built-in control loops of a cluster. Several of those loops need
credentials of their own. This page lists the keys and files that the controller manager reads, and explains
what each one is used for.

<!-- body -->
## Files the controller manager reads

A typical control-plane node provides the following to `kube-controller-manager`:

* A kubeconfig file, which the controller manager uses to authenticate to the API server.
* A cluster signing CA certificate and key, used by the certificate signing controller.
* A root CA file, which is published to Pods so they can verify the API server.
* A key file for signing service account tokens.

Each of these is passed as a command-line flag, usually from the static Pod manifest in
`/etc/kubernetes/manifests/kube-controller-manager.yaml`.

## Service account tokens

The token controller creates and maintains API tokens for service accounts. To sign these tokens,
`kube-controller-manager` uses the `--token-signing-key-file` flag. The file must contain a PEM-encoded
private key.

```yaml
spec:
  containers:
  - command:
    - kube-controller-manager
    - --token-signing-key-file=/etc/kubernetes/pki/sa.key
    - --root-ca-file=/etc/kubernetes/pki/ca.crt
    - --use-service-account-credentials=true
```

The `kube-apiserver` verifies the signature with the matching public key, which it reads from its own
`--service-account-key-file` flag.

## Per-controller credentials

By default, all control loops share one identity. With `--use-service-account-credentials=true`, each
control loop runs under a separate service account in the `kube-system` namespace. This makes it possible to
grant each loop only the permissions it needs through RBAC, and it makes audit log entries easier to attribute.

The service accounts and the cluster roles for the loops are created by the API server during bootstrap. You
can list them:

```shell
kubectl get serviceaccounts -n kube-system | grep controller
```

## Certificate signing

The certificate signing controller signs `CertificateSigningRequest` objects. It needs a CA certificate and
key, supplied by `--cluster-signing-cert-file` and `--cluster-signing-key-file`. If either is missing, the
controller does not sign requests and they stay in the pending state.

Keep the cluster signing key separate from the key that signs service account tokens. They serve different
purposes, and sharing material between them makes a compromise more damaging.

## Leader election

Only one `kube-controller-manager` instance is active at a time. Instances compete for a lease, and the holder
runs the control loops. The other instances stand by. Leader election is enabled by default and is
controlled by `--leader-elect`.

You can see which instance holds the lease with:

```shell
kubectl get lease kube-controller-manager -n kube-system -o yaml
```

All instances need access to the same key files, so that any of them can take over without a gap in
token issuance or certificate signing.

## Protecting the key files

The files listed on this page are sensitive:

* Restrict read access to the user that runs the controller manager.
* Do not store them in container images or version control.
* Back them up in an encrypted location, because losing the CA key or the token signing key forces you to
  reissue credentials across the whole cluster.

## {{% heading "whatsnext" %}}

* [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/)
* [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/)
* [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
