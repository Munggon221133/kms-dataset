---
title: Adding Nodes to a kubeadm Cluster
content_type: concept
weight: 47
---

<!-- overview -->

This page describes the ways in which machines join a cluster that was created with
kubeadm, what each method needs, and how to prepare the control plane so that joins
succeed. It is aimed at administrators who run production clusters.

<!-- body -->

## Join methods

A machine can join a kubeadm cluster in two roles:

- as a worker node, which runs workloads
- as an additional control-plane node, which runs the control-plane components

Both roles use the `kubeadm join` command. The command needs the address of the API server,
a credential that proves the machine may join, and a way to verify the identity of the
control plane.

## Bootstrap tokens

The most common credential is a bootstrap token. A token has the form
`abcdef.0123456789abcdef`: a six-character ID, a dot, and a sixteen-character secret.

Bootstrap tokens expire after 48 hours by default. When the token expires, the Secret
that stores it is removed from the `kube-system` namespace, and a machine that presents
it is rejected.

You can create a token on a control-plane node at any time:

```shell
kubeadm token create --print-join-command
```

The command prints a complete `kubeadm join` line that you can paste on the machine
that should join.

To choose a different lifetime for a single token, use the `--ttl` flag with a duration
such as `2h` or `72h`.

## Discovery

The token lets the control plane trust the joining machine. The joining machine
needs a way to trust the control plane as well. There are two options:

1. Pass the hash of the cluster CA public key with `--discovery-token-ca-cert-hash`.
1. Provide a kubeconfig file with the cluster information through `--discovery-file`.

The first option is easier to automate, because the hash can be computed from
`/etc/kubernetes/pki/ca.crt` on a control-plane node.

## Joining control-plane nodes

To add a control-plane node, you also need the certificates that the control plane shares.
There are two ways to provide them:

- Copy the files manually from an existing control-plane node.
- Upload them to a Secret in the cluster with `kubeadm init phase upload-certs`, and
  pass the printed key to `kubeadm join` with `--certificate-key`.

The uploaded certificates are encrypted with the key, and the Secret is deleted after
two hours, so run the upload phase shortly before the join.

## Preparing machines

Before a machine joins, check that:

- a container runtime is installed and running
- `kubelet`, `kubeadm` and `kubectl` are installed at compatible versions
- swap is disabled
- the machine can reach the API server endpoint on port 6443
- the ports that the kubelet needs are open between the nodes

You can run the preflight checks alone, without joining:

```shell
kubeadm join phase preflight --config join.yaml
```

## Using a configuration file

For repeatable joins, put the settings in a configuration file instead of passing flags:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: JoinConfiguration
discovery:
  bootstrapToken:
    apiServerEndpoint: "10.0.0.10:6443"
    token: "abcdef.0123456789abcdef"
    caCertHashes:
    - "sha256:<hash>"
nodeRegistration:
  name: worker-07
```

Pass it with `kubeadm join --config join.yaml`. Treat this file as sensitive, because
it contains a credential.

## Verifying a join

After `kubeadm join` completes, check from a control-plane node that the machine
registered:

```shell
kubectl get nodes
```

The node appears in the list, and its status becomes `Ready` once the network plugin
runs on it. If the node stays `NotReady`, look at the kubelet logs on the machine with
`journalctl -u kubelet`.

## Troubleshooting

- If `kubeadm join` hangs at the discovery step, confirm that the API server address
  is reachable and that the token has not expired.
- If the join fails with a CA hash error, recompute the hash on the control-plane node.
- If a machine was used in another cluster earlier, run `kubeadm reset` on it before you
  join it again.

## {{% heading "whatsnext" %}}

* Read [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
* Learn about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).
