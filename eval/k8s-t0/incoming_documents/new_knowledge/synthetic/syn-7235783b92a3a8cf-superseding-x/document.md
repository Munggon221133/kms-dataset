---
title: Configure the service account token signing key
content_type: concept
---

The kube-controller-manager signs service account tokens so workloads can authenticate to the Kubernetes API. The API server verifies those tokens with the corresponding public key. Signing and verification settings must agree on the trusted key material, and private signing keys should be protected as sensitive control-plane credentials.

## Configure the signing key

In Kubernetes v1.21, kube-controller-manager uses `--service-account-signing-key-file` instead of `--service-account-private-key-file` to identify the private key used to sign service account tokens. Supply a file path that is readable by the controller manager process and keep the key out of worker nodes and application containers.

A control-plane configuration might include:

```text
--service-account-signing-key-file=/etc/kubernetes/pki/sa.key
--service-account-key-file=/etc/kubernetes/pki/sa.pub
```

The first setting identifies the signing key; the public key must be trusted by the API server for verification. The exact flags and formats depend on the Kubernetes release and distribution. Consult the component reference and inspect the active process arguments before changing a live control plane.

## Plan key rotation

Rotating a signing key requires coordination between token issuance and verification. During a transition, configure verifiers to trust both the old and new public keys where supported, switch signing to the new private key, and allow existing tokens to expire or be replaced. Removing the old verification key too early can invalidate tokens that workloads still present.

Store private key backups encrypted and restrict access to the control-plane administrators who operate the signer. Audit access to the key file and avoid printing its contents. If the key is suspected to be compromised, treat it as a security incident and follow the cluster's credential rotation procedure.

## Diagnose token failures

When a workload receives an authentication error, check the token issuer, audience, expiration, API server verification keys, and control-plane clocks. A valid token can still be unauthorized for an API operation; inspect RBAC separately from authentication. If the controller manager cannot read its signing key, review file mounts, ownership, permissions, and service logs.

Projected service account tokens are short-lived and kubelet refreshes them in Pods. Applications should reread the projected file rather than caching a token indefinitely. Keep token lifetimes and signer rotation procedures documented so that application teams know how to handle credential refresh without exposing tokens in logs.


Test key rotation on every control-plane instance before removing a prior public key. Confirm that old and new tokens authenticate during the transition, then review issuance and authentication metrics. Keep a rollback plan that states which verification keys remain trusted if the new signer fails, and record the expected completion date for retiring the old key.
