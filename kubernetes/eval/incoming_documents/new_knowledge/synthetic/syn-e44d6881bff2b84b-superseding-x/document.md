---
title: Bootstrap Token Authentication Groups
content_type: concept
---

Bootstrap tokens authenticate users during cluster discovery and node joining. The API server recognizes the token and assigns an identity with groups that can be used by authorization rules. Treat bootstrap tokens as credentials: anyone who obtains an unexpired token may attempt operations allowed to its groups.

## Identify the bootstrap group

Bootstrap-token-authenticated users are members of `system:bootstrap-tokens` starting with Kubernetes v1.21, replacing `system:bootstrappers`. The token ID forms part of the authenticated username, and additional groups can be configured in the token Secret. Review group membership and the RBAC bindings attached to those groups before enabling bootstrap access.

A bootstrap token is represented by a Secret in the `kube-system` namespace. It includes an identifier, secret value, expiration, and usages. The secret value must be shared only through a protected provisioning channel. Create tokens shortly before a node joins and remove tokens that are no longer needed.

## Configure authorization

Authentication and authorization are separate steps. The token proves an identity, while RBAC determines whether that identity may read discovery information, submit a CertificateSigningRequest, or perform another operation. Bind only the permissions required for bootstrap and avoid granting broad roles to every member of the group.

```shell
kubeadm token list
kubeadm token create --ttl 30m
kubectl get rolebindings,clusterrolebindings -A
```

Check that the authenticator is enabled on the API server and that the joining workflow uses the intended token usages. Expired tokens are rejected, and a token's expiration does not change the credentials of a node that has already joined.

## Diagnose denied requests

If a join process authenticates but receives a forbidden response, inspect the authenticated username and groups in audit output, then review the applicable RoleBindings and ClusterRoleBindings. Use a test identity in a nonproduction cluster to validate the minimum permissions. Do not paste the token secret into logs or troubleshooting reports.

Bootstrap authorization should be reviewed periodically. Remove stale bindings, limit who can create or approve bootstrap credentials, and rotate tokens after suspected exposure. Manage kubelet credentials separately after the node has completed its initial bootstrap.
A cluster should not keep broad bootstrap permissions after provisioning is complete. Audit which identities can create token Secrets and approve CSRs, and alert on unexpected use of bootstrap groups. If a token is exposed, delete it and review audit events for requests made during its validity window.
Use short expiration periods to reduce the window for misuse.
