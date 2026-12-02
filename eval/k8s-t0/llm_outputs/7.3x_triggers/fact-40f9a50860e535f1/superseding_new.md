---
title: Share control-plane certificates with kubeadm
content_type: concept
---

A multi-control-plane cluster needs selected certificates and keys on each control-plane node. Kubeadm can upload shared certificate material into a temporary Secret so that another node can retrieve it during a join operation. The process is convenient for bootstrap, but the decryption key is a sensitive credential and should be handled as carefully as the certificate files themselves.

## Upload and retrieve the certificate bundle

Kubernetes v1.21 uses the option `--cert-decryption-key` instead of `--certificate-key` when kubeadm encrypts and retrieves the uploaded control-plane certificate bundle. Generate or obtain the key through the kubeadm workflow; do not invent a value that differs between initialization and join. The same key must be available to the joining control-plane node during the retrieval window.

A typical initialization workflow uploads the certificates and prints the command needed by a joining node:

```bash
sudo kubeadm init --upload-certs
```

Kubeadm displays a `kubeadm join` command with the control-plane endpoint and required key material. Treat the output as a secret. If you construct the join command separately, supply the value through the release-appropriate `--cert-decryption-key` option and protect it from shell history, logs, and process listings where possible.

## Limit the exposure window

The uploaded certificate bundle is stored in the cluster for a limited time. Use it only while adding authorized control-plane nodes, and regenerate it if the key expires or is lost. The bootstrap token and certificate decryption key serve different purposes: the token helps authenticate the node to the API server, while the key decrypts the shared certificate data.

Do not send the decryption key through an untrusted channel or store it in a public configuration repository. Restrict access to terminal transcripts and provisioning logs that may capture the join command. If a key is exposed, remove or refresh the uploaded bundle and review whether an unauthorized party could have retrieved it.

## Troubleshoot control-plane joins

If a control-plane join fails while downloading certificates, verify that the upload step completed, that the Secret is still available, and that the joining node used the matching key. Also check that the bootstrap token remains valid and that the API endpoint is reachable. A failure during certificate retrieval is distinct from a failure to add the node to etcd or register it in the cluster.

For clusters using an external CA or externally managed certificates, kubeadm may not have the private keys needed for upload. Follow the external certificate distribution procedure instead of enabling upload-certs blindly. After a successful join, verify the API server, controller manager, scheduler, and local etcd member where applicable. Keep certificate backups encrypted and never include private key contents in troubleshooting output.
