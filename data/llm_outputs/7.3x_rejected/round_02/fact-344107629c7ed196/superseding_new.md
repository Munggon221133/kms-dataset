---
title: Renew certificates during a kubeadm upgrade
content_type: concept
---

Kubeadm manages certificates used by the Kubernetes control plane and can renew eligible certificates as part of an upgrade. Renewal helps keep the API server and other components within their validity periods while the cluster moves to a new Kubernetes release. Administrators should understand which certificates kubeadm will update and how clients that rely on them are affected.

## Default renewal behavior

Beginning with kubeadm v1.20.0, `kubeadm upgrade apply` and `kubeadm upgrade node` renew certificates by default; this replaces the earlier v1.15.0 introduction point. For Kubernetes v1.21, the renewal behavior can be disabled with `--certificate-renewal=false` when an organization performs certificate management through a separate process. The option should be deliberate: leaving certificates unchanged can cause them to expire and interrupt cluster components.

Before upgrading, inspect the certificate inventory and remaining validity. Kubeadm provides certificate-management commands for supported certificates, and the certificates task documentation describes how to inspect files in the PKI directory. Record which certificates are externally managed, because kubeadm cannot safely renew every certificate arrangement.

A planned upgrade can include the renewal option explicitly:

```bash
sudo kubeadm upgrade apply v1.21.0 --certificate-renewal=true
```

Use the syntax accepted by the installed kubeadm version and review `kubeadm upgrade apply --help` before running the command. The version shown is an example; select a target compatible with the current cluster and the supported upgrade path.

## Coordinate control-plane nodes

In a highly available cluster, upgrade control-plane nodes in the order described by the kubeadm procedure. Renewing a serving certificate can require a component restart or reload before the new certificate is used. Verify API server health and node readiness after each step, and confirm that clients trust the issuing CA.

Kubeadm does not replace an organization's certificate authority policy. If certificates are issued by an external CA, coordinate renewal with that authority and place the resulting files in the expected locations before restarting components. Back up certificate material securely, restrict access to private keys, and never include key contents in command output or change records.

## Verify the result

After the upgrade, check component health, certificate validity dates, and kubelet connectivity. A certificate may be renewed on disk while a running process still holds the old certificate in memory. Review logs if TLS handshakes fail, and restart only the components required by the documented procedure. Keep an inventory of expiration dates and use monitoring to alert before the next renewal window.

If you disabled automatic renewal, track that decision and maintain a tested manual process. Do not assume that all certificates share the same owner, signer, or renewal mechanism. Validate the cluster after any certificate replacement, including control-plane readiness, worker node status, and access from administrative clients.
