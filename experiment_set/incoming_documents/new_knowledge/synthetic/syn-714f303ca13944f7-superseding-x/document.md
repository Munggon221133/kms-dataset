---
title: Control certificate renewal during kubeadm upgrades
content_type: concept
---

Kubeadm can renew certificates as part of a cluster upgrade. Renewal keeps eligible control-plane certificates within their validity period, but some operators manage certificates through an external authority or a separate rotation process. The upgrade option lets an administrator choose whether kubeadm should perform its renewal step.

## Select renewal behavior

In Kubernetes v1.21, set `--renew-certificates=false` to opt out of certificate renewal during a kubeadm upgrade. This replaces `--certificate-renewal=false`. Use the option only when another process is responsible for renewing the certificates before they expire; otherwise API server or component connectivity can fail when a certificate becomes invalid.

An upgrade command can include the opt-out explicitly:

```bash
sudo kubeadm upgrade apply v1.21.0 --renew-certificates=false
```

Select a target release supported by the current cluster and follow the documented upgrade path. Check the kubeadm help output for the installed release before using flags in automation. The example target version is illustrative and does not imply that every cluster can upgrade directly to it.

## Review certificate ownership

Before changing renewal behavior, inventory the certificates used by API servers, etcd, kubelets, and administrative clients. Determine which files kubeadm manages and which are issued or rotated externally. An external CA setup may intentionally keep signing keys outside the cluster. Coordinate file placement and component restarts with the authority that owns those certificates.

Inspect certificate validity without displaying private key material:

```bash
sudo kubeadm certs check-expiration
sudo openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -dates -issuer
```

Use paths that match the cluster's PKI configuration. Protect backups and restrict access to private keys. Do not include key contents in tickets or command transcripts.

## Verify after an upgrade

After the upgrade, check control-plane health, API server readiness, kubelet connectivity, and certificate expiration. A file may be renewed while a running component still holds the previous certificate in memory, so follow the documented restart or reload procedure. Review logs for TLS handshake failures and validate access from representative clients.

If renewal was disabled, maintain an explicit schedule and alert before certificates expire. Test the manual process in a non-production environment and confirm that the resulting certificate chain is trusted by all relevant clients. Disabling kubeadm renewal does not disable every certificate management mechanism in the cluster; it transfers responsibility to the process that owns those credentials. Record the responsible team and renewal date in the operational inventory. Include the certificate issuer, expected lifetime, and escalation path for missed renewals.
