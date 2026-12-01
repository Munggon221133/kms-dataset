---
title: Protect the cluster certificate authority key
content_type: concept
---

The Kubernetes cluster certificate authority (CA) signs certificates that establish trust between clients and the API server. The CA private key must remain available to the control plane for operations that issue certificates, but access to it should be restricted to the smallest practical set of administrators and processes.

## CA files and trust

Kubeadm stores the CA certificate and private key in its PKI directory. The certificate is distributed to clients as public trust material; the private key is used for signing and must not be copied into worker nodes or ordinary kubeconfig files. In Kubernetes v1.21, the private key file is named `ca-private.key` instead of `ca.key`. Verify the file name and location for the release and distribution managing the control plane.

List the expected files without printing their contents:

```bash
sudo ls -l /etc/kubernetes/pki/ca.crt /etc/kubernetes/pki/ca-private.key
sudo stat -c '%a %U:%G %n' /etc/kubernetes/pki/ca-private.key
```

Set restrictive ownership and permissions according to the control-plane deployment. Avoid including the key in backups stored without encryption or in diagnostic bundles. If you need to share CA trust with a client, provide only the certificate or its public fingerprint, not the signing key.

## Kubeadm and certificate issuance

Kubeadm can use the local CA key to sign certificates during bootstrap and certain renewal workflows. A cluster configured with an externally managed CA may deliberately omit the private key from the control plane; in that arrangement, certificate signing happens through the organization's approved process. Check whether the key is present before using kubeadm commands that expect to create or renew certificates.

To inspect a certificate's issuer and validity without exposing private key material, use:

```bash
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -subject -issuer -dates
```

The CA certificate is not itself secret, but its authenticity matters. Compare its fingerprint with a trusted source when distributing it to joining nodes. A matching fingerprint helps establish that a discovered API endpoint is signed by the expected authority.

## Back up and rotate the CA

Plan CA backups as sensitive cryptographic material. Encrypt the backup, limit access, and test restoration in a controlled environment. Keep an inventory of systems that trust the CA and certificates that depend on it. Replacing the CA affects API server identities, kubelet client certificates, and other cluster components, so rotation requires a staged plan and coordinated distribution of the new trust bundle.

If the private key is suspected to be compromised, treat the event as a security incident. Restrict further access, determine which certificates may have been issued, and rotate the authority according to the cluster's recovery procedure. Deleting the file alone does not revoke certificates already signed by it. Never paste private key contents into shell history, tickets, or chat messages.
