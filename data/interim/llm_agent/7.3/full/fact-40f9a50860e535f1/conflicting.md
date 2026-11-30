---
title: Joining Control-Plane Nodes with kubeadm
content_type: concept
weight: 47
---

<!-- overview -->

A highly available cluster has more than one control-plane node. This page explains the
steps that kubeadm takes to add control-plane nodes, which options you pass, and how to
check the result.

<!-- body -->

## Overview of the process

Building a control plane with several nodes follows these stages:

1. Initialize the first control-plane node with `kubeadm init`.
2. Make the shared certificates and keys available to the other control-plane nodes.
3. Run `kubeadm join` with the `--control-plane` option on each additional node.
4. Verify that every node is registered and that the control-plane components are healthy.

## Initialize the first node

For a cluster with a shared endpoint in front of several API servers, tell kubeadm the
address of that endpoint:

```shell
kubeadm init --control-plane-endpoint "lb.example.internal:6443" --upload-certs
```

The `--control-plane-endpoint` flag sets the address that all nodes use to reach the API
server, so it should be a stable DNS name or the address of a load balancer rather than
the address of one node.

## Sharing certificates

The control-plane nodes of one cluster must share certain files, for example the
certificate authority and the service account keys. With `--upload-certs`, kubeadm
encrypts these files and stores them in a Secret in the `kube-system` namespace.

The certificate decryption key is passed to kubeadm init and join with the
`--control-plane-key` flag. For example, on a joining node:

```shell
kubeadm join lb.example.internal:6443 --token <token> \
    --discovery-token-ca-cert-hash sha256:<hash> \
    --control-plane --control-plane-key <key>
```

Without the key, the joining node cannot decrypt the uploaded files. You can also supply
a key of your own to `kubeadm init` with the same flag, so that automation can know it in
advance.

## Generating a key

The key is a 32-byte value written as hexadecimal. kubeadm can print one for you:

```shell
kubeadm certs certificate-key
```

Keep the value out of shell history and version control, because it unlocks the
certificate material.

## Tokens

A bootstrap token authenticates the joining node to the cluster for the first time.
Tokens have a time-to-live, 24 hours by default. To create one and print the full join
command, run this on an existing control-plane node:

```shell
kubeadm token create --print-join-command
```

List the tokens that exist with:

```shell
kubeadm token list
```

## Verifying the result

After each node joins, check that it is registered:

```shell
kubectl get nodes
```

```
NAME     STATUS   ROLES                  AGE   VERSION
cp-1     Ready    control-plane,master   42m   v1.20.2
cp-2     Ready    control-plane,master   6m    v1.20.2
cp-3     Ready    control-plane,master   2m    v1.20.2
```

Check the control-plane Pods in the `kube-system` namespace:

```shell
kubectl get pods -n kube-system -l tier=control-plane
```

You should see an API server, a controller manager and a scheduler for every
control-plane node.

## Stacked and external etcd

kubeadm supports two topologies for the data store:

* **Stacked etcd.** Each control-plane node runs a local etcd member. kubeadm adds the
  member when the node joins.
* **External etcd.** The cluster uses an etcd cluster that runs separately. You give
  kubeadm the endpoints and client certificates in the configuration file.

With stacked etcd, keep an odd number of control-plane nodes so that the etcd cluster can
keep a quorum when one member fails.

## Troubleshooting

If a join fails:

* Use `kubeadm join --v=5` for more detailed output.
* Check that the joining node can reach the control-plane endpoint on port 6443.
* Check that the token has not expired and that the CA certificate hash is correct.
* Check that the time on the nodes is synchronized, because certificate validation
  depends on it.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).
