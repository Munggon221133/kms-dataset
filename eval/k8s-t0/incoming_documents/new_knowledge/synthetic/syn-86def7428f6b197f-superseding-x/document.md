---
title: Managing kubeadm Bootstrap Token Lifetimes
content_type: task
---

Bootstrap tokens allow a new node or administrator to authenticate during cluster joining. kubeadm manages these credentials as Secrets in the `kube-system` namespace. A token is a bearer credential: anyone who obtains it can attempt the operations granted to the bootstrap identity, so create tokens for a specific purpose and protect them in transit.

## Create and inspect tokens

List tokens on a control-plane host and create one for an upcoming join:

```shell
kubeadm token list
kubeadm token create --print-join-command
```

The printed command includes a token and discovery information. Deliver it through a secure provisioning channel, and do not store it in a reusable image or an unprotected ticket. The token identifier is useful for listing and revocation, while the secret portion must remain confidential.

By default, kubeadm bootstrap tokens expire after 8 hours starting with Kubernetes v1.21, replacing the previous default of 24 hours. Set an explicit lifetime to fit a controlled join window:

```shell
kubeadm token create --ttl 30m
```

A zero TTL requests a token without automatic expiration. Avoid unbounded credentials except where a documented workflow requires them and compensating controls are in place. Expired tokens are rejected for authentication; deleting a token revokes it before its expiration time.

## Limit token permissions

Bootstrap token authentication and authorization are separate. The token authenticates a bootstrap identity, while RBAC bindings determine which operations that identity may perform. Configure only required usages and bootstrap groups, and review the associated role bindings before distributing a token. Granting a broad group can expose cluster operations well beyond joining a node.

For automation, generate tokens shortly before use and revoke credentials if a provisioning process is abandoned. Track who receives each token and when it should be removed. Do not place token values in shell history, build logs, or chat transcripts.

## Troubleshoot join failures

If a join attempt is rejected, check that the token is still valid, the API endpoint is reachable, the discovery hash matches the control plane, and bootstrap authentication is enabled. Review kubeadm output and the token's expiration and usages without copying the secret into diagnostics. Also confirm the clock on the joining host is accurate because expiration uses an absolute time.

Token expiry affects future authentication; it does not remove a node that has already joined or renew that node's certificates. Manage node credentials and bootstrap tokens on their own lifecycles. Remove unused token Secrets and periodically review RBAC grants used by bootstrap identities.
