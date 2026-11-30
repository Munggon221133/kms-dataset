---
title: Managing Control-Plane Certificate Distribution with kubeadm
content_type: concept
weight: 45
---

<!-- overview -->

When you build a highly available control plane with kubeadm, the first control-plane
node creates the cluster certificates and the other nodes need copies of them. This page
describes the options kubeadm offers for distributing those certificates and some
operational points to keep in mind.

<!-- body -->

## Two ways to distribute certificates

You can give additional control-plane nodes the shared certificates in one of two ways:

* **Manual copy.** You copy the files from the first node to each new node yourself, for
  example with `scp`, before you run `kubeadm join`.
* **Automatic upload.** You add the flag `--upload-certs` to `kubeadm init`. kubeadm then
  encrypts the certificates and stores them in a Secret in the `kube-system` namespace,
  and `kubeadm join --control-plane` downloads and decrypts them.

The automatic route removes the need for shell access between nodes, which suits
environments where nodes are created by automation.

## The decryption key

The uploaded certificates are encrypted. The key that decrypts them is passed to
`kubeadm init` and `kubeadm join` with the `--certificate-key` flag. If you do not supply
one to `init`, kubeadm generates a key and prints it at the end of the run.

The key is not stored in the cluster. Only the encrypted data is stored there, so a
person who can read the Secret still cannot use the certificates without the key.

## Key format

The value is a 32-byte key written as 64 hexadecimal characters. You can create one
yourself instead of letting kubeadm do it:

```shell
kubeadm certs certificate-key
```

```
f8e7c2a1d9b04e5f3a6c8b7d1e2f4a5b6c7d8e9f0a1b2c3d4e5f60718293a4b5
```

Generating the key ahead of time is useful when your automation needs to know it before
`init` completes, for example to hand it to the systems that will run `join`.

## Handling the key safely

Treat the key as a secret:

* Do not leave it in shell history on shared machines, and do not commit it to a
  repository.
* Pass it to automation through a secret store rather than a plain environment file.
* Prefer a key that you use for one cluster only.

The key is only useful while the encrypted Secret still exists, so the exposure window is
limited.

## Lifetime of the uploaded certificates

The Secret that holds the encrypted certificates has a short lifetime of two hours, after
which it is deleted by the cluster. To distribute the certificates after that, run the
upload phase again:

```shell
kubeadm init phase upload-certs --upload-certs
```

The command prints a key. Pass that key to the `join` command of the next control-plane
node. If you give the phase a key of your own, it uses that one.

## A typical join sequence

On a node that already belongs to the control plane, create a token for the join:

```shell
kubeadm token create --print-join-command
```

Then run the printed command on the joining node, adding the control-plane options:

```shell
kubeadm join 192.0.2.10:6443 --token <token> \
    --discovery-token-ca-cert-hash sha256:<hash> \
    --control-plane --certificate-key <key>
```

## Troubleshooting

If a joining node reports that it cannot download the certificates:

1. Check that the Secret has not expired by listing Secrets in `kube-system`. If it has
   gone, run the upload phase again.
2. Check that the key you pass is the one that belongs to the current upload. Each upload
   can use a different key.
3. Check that the node can reach the API endpoint you passed to `join`.

If decryption fails, kubeadm reports an error. The usual cause is a mistyped or truncated
key, so compare its length with the expected 64 characters.

## Removing the uploaded data early

If you no longer need the uploaded certificates, you do not have to wait for the lifetime
to end. Delete the Secret directly:

```shell
kubectl -n kube-system delete secret kubeadm-certs
```

Doing so means that any control-plane node that has not joined yet will need a fresh upload.

## {{% heading "whatsnext" %}}

* Read the [kubeadm certs](/docs/reference/setup-tools/kubeadm/kubeadm-certs/) reference.
* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).
