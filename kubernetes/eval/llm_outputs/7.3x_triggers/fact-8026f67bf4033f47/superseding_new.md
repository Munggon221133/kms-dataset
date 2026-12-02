---
title: Configure the cluster certificate signer
content_type: task
---

The Kubernetes certificate signing workflow lets clients request certificates through CertificateSigningRequest objects. A controller manager can sign eligible requests using a cluster signing certificate and private key. These credentials establish trust for certificates issued to kubelets and other cluster clients, so they must be stored securely and configured consistently with the API server's trust settings.

## Provide signing credentials

Kubernetes v1.21 uses `--cluster-signing-private-key-file` instead of `--cluster-signing-key-file` for the controller manager's signing key path. The certificate is specified separately with `--cluster-signing-cert-file`. Both files must be readable by the controller manager process, and the private key must remain protected from ordinary workloads and users.

A controller manager configuration may include:

```text
--cluster-signing-cert-file=/etc/kubernetes/pki/ca.crt
--cluster-signing-private-key-file=/etc/kubernetes/pki/ca.key
```

Use the certificate authority intended for the requested signer. The example paths are common in kubeadm clusters, but externally managed CA deployments may use a different process and omit the private key from the control plane. Do not copy private key material to worker nodes to work around a signing error.

## Review signing requests

List pending requests and inspect their signer name, usages, subject, and requested duration:

```bash
kubectl get csr
kubectl describe csr node-client
kubectl get csr node-client -o yaml
```

Approval and signing are separate steps. The signer controller processes eligible approved requests; an administrator or approver must ensure that the requester is entitled to the identity before approving it. Avoid automatic approval rules that accept arbitrary subjects or signer names.

## Diagnose signing failures

If a request remains approved without a certificate, verify the signer name, requested usages, controller manager configuration, and private key permissions. Review controller logs for certificate parsing or file access errors. Check the certificate validity and issuer without printing key contents:

```bash
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -subject -issuer -dates
```

A signed certificate may still fail authentication if clients do not trust its issuer or if its subject does not match the expected identity. Confirm that the API server trusts the corresponding public key and that the certificate is valid for its intended purpose.

Protect signing keys with restricted ownership, encrypted backups, and an auditable rotation process. If the key is exposed, treat it as a security incident: identify certificates that may have been issued and rotate trust according to the cluster's recovery plan. Do not include private key contents in tickets, logs, or diagnostic bundles.

The admission controller set also affects API behavior during upgrades. Keep the selected controllers consistent across highly available API server instances so requests are not admitted differently depending on which instance receives them. When an option is unsupported or misspelled, inspect API server startup logs and verify the running process arguments rather than assuming the configured list took effect.
