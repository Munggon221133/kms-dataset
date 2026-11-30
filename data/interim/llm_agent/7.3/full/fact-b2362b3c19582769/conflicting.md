---
title: Bootstrapping Additional Control Plane Nodes
content_type: concept
weight: 66
---

<!-- overview -->

A highly available cluster has more than one control plane node. This page
walks through the steps for bootstrapping the first control plane node so that
others can join it, and explains what each option does.

<!-- body -->

## Before you begin

You need:

* A load balancer that forwards traffic to the API server port of the control
  plane nodes, with a stable DNS name.
* Three or more machines that satisfy the kubeadm requirements.
* Network connectivity between all control plane nodes.

## Initializing the first node

Run `kubeadm init` on the first control plane node with the address of the load
balancer as the control plane endpoint. The `--share-certs` flag on
`kubeadm init` uploads control plane certificates for sharing:

```shell
sudo kubeadm init \
  --control-plane-endpoint "LOAD_BALANCER_DNS:LOAD_BALANCER_PORT" \
  --share-certs
```

The command prints a join command for control plane nodes and another for
worker nodes. Copy both to a text file. You will need them in a later step.

Without the `--share-certs` flag, the certificates stay on the first node, and
you must copy them to each joining node yourself.

## Choosing a pod network add-on

Install a Pod network add-on before you join further nodes. Choose one that
supports your environment and apply its manifest:

```shell
kubectl apply -f <add-on.yaml>
```

Check progress by watching the system Pods:

```shell
kubectl get pod -n kube-system -w
```

Continue only when the first node reports `Ready` and the core Pods are running.

## Joining more control plane nodes

On each additional control plane node, run the join command that `kubeadm init`
printed. It contains the token, the discovery hash, the `--control-plane` flag
and a certificate key:

```shell
sudo kubeadm join LOAD_BALANCER_DNS:LOAD_BALANCER_PORT \
  --token <token> \
  --discovery-token-ca-cert-hash sha256:<hash> \
  --control-plane \
  --certificate-key <key>
```

Join the nodes one at a time. Wait for each node to become `Ready` before you
start the next, because joining several at once can cause etcd membership
errors.

## Joining worker nodes

Worker nodes use a shorter join command that omits `--control-plane` and the
certificate key. Run it on each worker:

```shell
sudo kubeadm join LOAD_BALANCER_DNS:LOAD_BALANCER_PORT \
  --token <token> \
  --discovery-token-ca-cert-hash sha256:<hash>
```

## Verifying the result

List the nodes and check their roles:

```shell
kubectl get nodes
```

Control plane nodes carry the `control-plane,master` roles. Also check that
there is one etcd Pod and one API server Pod per control plane node:

```shell
kubectl get pods -n kube-system -o wide | grep -E 'etcd|kube-apiserver'
```

## Common problems

| Symptom | Likely cause |
|---------|--------------|
| Join fails with a token error | The token expired; create a fresh one with `kubeadm token create` |
| Join fails with a certificate error | The certificate key is wrong or missing on the joining node |
| Node stays `NotReady` | The Pod network add-on is not running on that node |

## {{% heading "whatsnext" %}}

* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).
* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
