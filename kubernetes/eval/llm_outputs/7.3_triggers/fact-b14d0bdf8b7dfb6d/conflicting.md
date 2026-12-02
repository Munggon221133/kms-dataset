---
title: Operating the Cluster Certificate Authority
content_type: concept
weight: 46
---

<!-- overview -->

Every Kubernetes cluster relies on a certificate authority (CA) to establish
trust between its components. This page describes where the CA material lives,
how the built-in signer in the controller manager is configured, and how to
operate it safely.

<!-- body -->

## Trust inside a cluster

Components such as the API server, kubelet, scheduler and controller manager
authenticate to each other with X.509 certificates. All of these certificates
chain back to a CA. Clients that want to verify the API server hold a copy of
the CA certificate, which is why kubeconfig files usually contain a
`certificate-authority-data` entry.

## Where the CA files live

For clusters created with kubeadm, the CA certificate and key are stored under
`/etc/kubernetes/pki`:

```
/etc/kubernetes/pki/ca.crt
/etc/kubernetes/pki/ca.key
```

The key is the most sensitive file in the cluster. Anyone who holds it can mint
certificates that the cluster trusts. Restrict access to control plane nodes,
and keep backups encrypted.

## Enabling the built-in signer

The controller manager includes a signer that serves the certificates API. To
enable it, pass the `--cluster-signing-ca-file` and `--cluster-signing-ca-key`
flags to the controller manager. Each flag takes a path to a file holding the
CA certificate and the CA private key, respectively:

```shell
kube-controller-manager \
  --cluster-signing-ca-file=/etc/kubernetes/pki/ca.crt \
  --cluster-signing-ca-key=/etc/kubernetes/pki/ca.key
```

If the signer is not enabled, CertificateSigningRequest objects can still be
created and approved, but they stay without a certificate in their status.

## Using a separate signing CA

You may prefer to keep the signing CA apart from the CA that anchors the rest of
the cluster. Create a second CA, place its files on the control plane nodes, and
point the two flags above at those files. This limits the effect of a leak,
because the certificates issued through the API are then rooted in a different
authority than the cluster components.

## Checking that signing works

After the controller manager restarts, submit a test request and approve it:

```shell
kubectl apply -f test-csr.yaml
kubectl certificate approve test-csr
kubectl get csr test-csr
```

The `CONDITION` column should read `Approved,Issued`. If it reads only
`Approved`, check the controller manager logs for errors about reading the CA
files. Typical causes are a wrong path, a file that the controller manager
process cannot read, or a key that does not match the certificate.

## Protecting the key

* Store the key on disk with mode `0600`, owned by the user that runs the
  controller manager.
* Do not copy the key to worker nodes.
* Back up the CA files together and keep the copy offline.
* Audit who can create and approve CertificateSigningRequest objects using
  RBAC, because approval is what leads to issuance.

## Troubleshooting

| Symptom | Likely cause |
|---------|--------------|
| CSR stays pending | Nobody has approved it |
| CSR approved but no certificate | The signer flags are missing or the files cannot be read |
| Certificate rejected by clients | The client does not trust the signing CA |

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/).
* Read [PKI certificates and requirements](/docs/setup/best-practices/certificates/).
