---
title: Inspecting Cluster Discovery Information in a kubeadm Cluster
content_type: concept
weight: 97
---

<!-- overview -->

When a node joins a cluster with a bootstrap token, it has to learn about the cluster before it
holds any credentials. kubeadm publishes this information in a ConfigMap that anonymous clients
can read. This page describes how to look at that information, how to verify it and how to
use it with the join workflow.

<!-- body -->

## Where the discovery data lives

kubeadm creates a ConfigMap called `cluster-info` in the `kube-public` namespace during
`kubeadm init`. It contains a small kubeconfig file under the key `kubeconfig`. That kubeconfig
holds the cluster CA certificate and the API server endpoint, and it has no user credentials.

Because the data is public by design, a RoleBinding allows the `system:unauthenticated`
group to read this one ConfigMap and nothing else in the namespace.

## Reading the ConfigMap

On a machine that has a working kubeconfig, use `kubectl`:

```shell
kubectl -n kube-public get configmap cluster-info -o yaml
```

A node that has no credentials can read the same data anonymously over HTTPS. Point `curl`
at the API server and skip certificate verification only for this inspection, since the whole
point of the next section is to establish trust:

```shell
curl -k https://<control-plane-host>:6443/api/v1/namespaces/kube-public/configmaps/cluster-info
```

## Understanding the signature keys

Every bootstrap token that is valid for signing adds a key to the ConfigMap. The key name is
`jws-kubeconfig-` followed by the token ID, and the value is a JSON Web Signature over the
kubeconfig content. The signature is computed with the token secret.

You can list the signature keys with:

```shell
kubectl -n kube-public get configmap cluster-info -o jsonpath='{.data}' | tr ',' '\n' | grep jws-kubeconfig
```

When a token expires or is deleted, its signature key is removed. If you see no `jws-kubeconfig-`
keys at all, no usable token exists, and a new node cannot validate the data. Create a token
with `kubeadm token create` to fix this.

## Verifying the data before you trust it

A joining node must not trust the ConfigMap blindly, since anyone on the network could answer
the request. There are two ways to establish trust:

* Pass `--discovery-token-ca-cert-hash` to `kubeadm join`. The node compares the hash of the
  public key of the CA it received with the value you supplied.
* Pass `--discovery-token-unsafe-skip-ca-verification` to skip this check. Use this only in
  isolated test environments.

You can compute the expected hash on the control plane node:

```shell
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt \
  | openssl rsa -pubin -outform der 2>/dev/null \
  | openssl dgst -sha256 -hex | sed 's/^.* //'
```

The result is passed as `sha256:<hash>` to the join command.

## Checking that anonymous access is intact

If joins fail with an authorization error, check that the Role and RoleBinding still exist:

```shell
kubectl -n kube-public get role,rolebinding
```

You should see a Role named `kubeadm:bootstrap-signer-clusterinfo` and a RoleBinding with the same name.
If an administrator removed them, discovery by token does not work, because the unauthenticated
request is rejected.

## Using a discovery file instead

You do not have to rely on the ConfigMap. `kubeadm join` can read a kubeconfig file from a local
path or an HTTPS URL with `--discovery-file`. This is useful when you cannot permit anonymous
reads on the API server.

```shell
kubeadm join --discovery-file /path/to/cluster-info.yaml
```

With a file, the trust comes from the file itself, so protect it the same way you protect any other
kubeconfig.

## Common problems

* **Hash mismatch.** The CA on the control plane differs from the one you hashed. Recompute the hash on the
  control plane node.
* **Timeout during discovery.** The node cannot reach the API server port. Check firewalls and the
  endpoint stored in the ConfigMap.
* **Missing signature.** The token used by the node has no matching `jws-kubeconfig-` key. Create a
  token again and retry.

## {{% heading "whatsnext" %}}

* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) to manage bootstrap tokens
* [Bootstrap tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) for the token format
