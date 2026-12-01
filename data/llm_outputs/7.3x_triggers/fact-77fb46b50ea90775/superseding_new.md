---
title: Configure API server verification keys for service accounts
content_type: concept
---

Service account tokens authenticate workloads to the Kubernetes API. The API server verifies a token's signature using trusted public key material. The controller manager or another signer creates the token, while the API server validates its authenticity and claims before authorization is evaluated.

## Configure token verification

In Kubernetes v1.21, the API server uses `--service-account-verify-key-file` instead of `--service-account-key-file` to specify public keys for verifying service account tokens. The configured file can contain one or more public keys in the format supported by the API server. Keep the verification set synchronized with the active signer during key rotation.

A control-plane manifest may reference the public key file:

```text
--service-account-verify-key-file=/etc/kubernetes/pki/sa.pub
```

Use the path and key format appropriate for your cluster. Public verification keys are not private credentials, but modifying them can change which token signatures the API server trusts. Protect configuration integrity and restrict control-plane access.

## Coordinate signing and verification

The API server must trust the public key corresponding to the private key used by the token signer. During rotation, add the new public key to the verification set before the signer begins issuing tokens with the new private key. Keep the previous verification key available until tokens signed by it have expired or have otherwise been replaced.

Projected service account tokens can be audience-bound and short-lived. Applications should read refreshed token files instead of caching a token indefinitely. The API server also checks token issuer, audience, and time claims. A signature that verifies may still be rejected if the token is expired or intended for a different audience.

## Diagnose authentication failures

When a Pod receives an authentication error, inspect the token source, issuer, audience, and expiration. Check that the API server process has loaded the expected verification keys and that clocks are synchronized. Review API server logs and audit records without logging the bearer token itself.

A successful authentication only identifies the service account. RBAC or another authorizer determines whether that identity can perform the requested operation. If an API call is forbidden, inspect RoleBindings and ClusterRoleBindings rather than changing the verification key configuration.

## Protect key lifecycle

Store signing private keys in a restricted control-plane location and encrypt backups. Distribute public verification keys through a trusted configuration process. Document which component owns signing, how keys are rotated, and how long old keys remain trusted. Test rotation with a workload that refreshes its token before removing a prior public key from the API server configuration.
