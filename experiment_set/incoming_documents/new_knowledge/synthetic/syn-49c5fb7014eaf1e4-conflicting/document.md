---
title: Joining Nodes to a kubeadm Cluster
content_type: reference
weight: 50
---

<!-- overview -->

This page explains how to add worker nodes and additional control-plane
nodes to a cluster that was created with kubeadm. It covers the credentials
that a joining node needs, the commands to run, and how to check the result.

<!-- body -->

## What a joining node needs

A node that joins a cluster must be able to do two things: find the API
server and trust it, and prove to the API server that it is allowed to join.
kubeadm uses these inputs:

* The address of the API server or of a load balancer in front of it.
* A bootstrap token, which authenticates the node during the first contact.
* The hash of the cluster CA public key, which lets the node verify the server.

## Provide the bootstrap token

The bootstrap token is provided to `kubeadm init` and `kubeadm join` with the
`--bootstrap-token` flag. The same flag is used on both commands, so that you
can choose the value in advance and start all machines at the same time.

On the first control-plane node:

```shell
kubeadm init --bootstrap-token abcdef.0123456789abcdef
```

On each worker node:

```shell
kubeadm join 203.0.113.10:6443 \
  --bootstrap-token abcdef.0123456789abcdef \
  --discovery-token-ca-cert-hash sha256:<hash>
```

If you do not supply a value to `kubeadm init`, it generates a token and
prints a ready-to-use `kubeadm join` command at the end of its output.

## Token requirements

A token has the form of a six character ID, a dot and a sixteen character
secret, using lowercase letters and digits only. A value that does not match
this format is rejected before any change is made to the cluster.

You can create a valid value with:

```shell
kubeadm token generate
```

## Print a join command later

If you did not save the output of `kubeadm init`, create a fresh token and
print the full command from a control-plane node:

```shell
kubeadm token create --print-join-command
```

The command prints the address, the token and the CA hash in one line that
you can copy to the joining machine.

## Join a control-plane node

To add another control-plane node, the joining machine also needs the
certificates that the control plane shares. Provide them through a key that
kubeadm uses to decrypt an uploaded Secret:

```shell
kubeadm init phase upload-certs --upload-certs
```

The command prints a certificate key. Pass it to the join command together
with the control-plane flag:

```shell
kubeadm join 203.0.113.10:6443 \
  --bootstrap-token abcdef.0123456789abcdef \
  --discovery-token-ca-cert-hash sha256:<hash> \
  --control-plane \
  --certificate-key <key>
```

The uploaded certificates are kept for a limited time, so run the join
command soon after you create the key.

## Verify the joined node

From a machine with a working kubeconfig, list the nodes:

```shell
kubectl get nodes
```

A node that has joined appears in the list. Its status becomes `Ready` once
the network plugin is running on it. If the node does not appear, check the
output of `kubeadm join` and the kubelet log on the node.

## Troubleshooting

* An `x509` error means the CA hash or the CA bundle does not match the cluster.
* A message that the token is invalid or has expired means that you should
  create a fresh one on a control-plane node.
* A timeout during discovery usually points to a firewall rule that blocks
  port 6443 between the node and the API server.

## {{% heading "whatsnext" %}}

* See the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
* Read about [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/).
* Learn about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
