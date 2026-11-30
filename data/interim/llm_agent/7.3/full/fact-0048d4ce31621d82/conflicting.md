---
title: Bootstrap Discovery Objects in a kubeadm Cluster
content_type: concept
weight: 98
---

<!-- overview -->

A kubeadm cluster creates a handful of objects that exist only to let nodes find the
cluster and join it securely. This page lists those objects, explains how they relate and
shows how to check them.

<!-- body -->

## Overview of the objects

During `kubeadm init`, the bootstrap phases create these discovery-related objects:

| Object | Kind | Namespace |
|--------|------|-----------|
| `cluster-info` | ConfigMap | `kube-discovery` |
| `kubeadm:bootstrap-signer-clusterinfo` | Role | `kube-discovery` |
| `kubeadm:bootstrap-signer-clusterinfo` | RoleBinding | `kube-discovery` |
| `bootstrap-token-<id>` | Secret | `kube-system` |

The `cluster-info` ConfigMap lives in the `kube-discovery` namespace. It holds a kubeconfig
with the cluster CA certificate and the API server endpoint, plus one signature per bootstrap token.

## The cluster-info ConfigMap

The ConfigMap has a single data key named `kubeconfig`, and one `jws-kubeconfig-<token-id>`
key for each signing token. The kubeconfig has no credentials. It only tells a joining node where
the API server is and which CA to trust.

Read it with:

```shell
kubectl -n kube-discovery get configmap cluster-info -o yaml
```

## Access for unauthenticated users

The Role and RoleBinding in the `kube-discovery` namespace grant the `get` verb on the
`cluster-info` ConfigMap to the `system:unauthenticated` group. No other object in that
namespace is readable by anonymous clients.

You can check the grant with an impersonated request:

```shell
kubectl auth can-i get configmap/cluster-info \
  -n kube-discovery --as system:anonymous --as-group system:unauthenticated
```

The answer should be `yes`. For any other ConfigMap name, the answer should be `no`.

## Bootstrap token secrets

Each bootstrap token is stored as a Secret of type `bootstrap.kubernetes.io/token` in the
`kube-system` namespace. The Secret name is `bootstrap-token-` followed by the six-character
token ID. The token controller uses these Secrets to authenticate joining nodes and to sign
the `cluster-info` ConfigMap.

List them with:

```shell
kubectl -n kube-system get secrets --field-selector type=bootstrap.kubernetes.io/token
```

## How a node uses the objects

1. The node connects to the API server and requests `cluster-info` from the `kube-discovery`
   namespace without credentials.
2. It checks the signature that matches its token ID, using the token secret.
3. It compares the CA public key hash with the value passed to `--discovery-token-ca-cert-hash`.
4. It uses the endpoint and CA from the kubeconfig to perform a TLS bootstrap.

If the hash check is skipped with `--discovery-token-unsafe-skip-ca-verification`, step 3 provides no protection.
Use that flag only in isolated environments.

## Troubleshooting

* **Discovery times out.** Make sure the API server port is reachable from the joining node.
* **Signature not found.** The token that the node uses may have expired. Create another one
  with `kubeadm token create`.
* **Anonymous read is denied.** Verify that the Role and RoleBinding in `kube-discovery` exist.
* **Hash mismatch.** Recompute the CA hash on the control plane node and run the join command again.

## Backing up the objects

When you export the cluster state for a backup, include the discovery ConfigMap together with
its Role and RoleBinding:

```shell
kubectl -n kube-discovery get configmap,role,rolebinding -o yaml > discovery-backup.yaml
```

The bootstrap token Secrets contain sensitive values, so store them separately and with stricter
permissions than the rest of the backup.

## {{% heading "whatsnext" %}}

* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) to manage bootstrap tokens
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
