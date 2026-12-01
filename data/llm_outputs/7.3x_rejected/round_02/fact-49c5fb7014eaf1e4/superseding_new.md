---
title: Create and manage kubeadm bootstrap tokens
content_type: concept
---

A kubeadm bootstrap token lets a new node authenticate during the initial join process. The token is a temporary shared credential used to discover cluster information and begin TLS bootstrapping. After the node receives its own client identity, it no longer needs the bootstrap token for ordinary API access.

## Create a token

Kubernetes v1.21 uses the `--bootstrap-token` option in place of `--token` when passing the token to kubeadm initialization and join workflows. Generate a token with kubeadm so that it has the expected format and expiration metadata:

```bash
sudo kubeadm token create --ttl 30m --print-join-command
```

The printed command includes the API endpoint, token, and discovery CA hash. Treat the complete command as a credential. Use a short time to live, deliver it to the intended node over a trusted channel, and avoid placing it in shell history, tickets, or shared logs.

A token can also be created without printing a join command:

```bash
sudo kubeadm token create --ttl 30m
sudo kubeadm token list
```

The token ID and secret together identify the credential. The token list shows its expiration and usages, but take care not to expose the full secret unnecessarily. Delete a token that is no longer needed:

```bash
sudo kubeadm token delete abcdef.0123456789abcdef
```

## Join a node securely

Use the join command on the node being enrolled. Token authentication does not remove the need to verify the cluster CA. Include the CA public key hash so the joining node can confirm it is connecting to the intended API server. The bootstrap token and certificate decryption key used for control-plane certificate sharing are separate credentials with distinct purposes.

Before running `kubeadm join`, confirm the endpoint is reachable, the node has a compatible kubelet and runtime, and the token has not expired. If discovery fails, inspect the token usages, expiration, CA hash, and API server address. Use a newly generated token after troubleshooting rather than repeatedly sharing an old credential.

## Limit token privileges

Bootstrap tokens are associated with groups and usages that govern authentication and signing request behavior. Review the cluster's bootstrap RBAC bindings and keep automatic approvals limited to the intended node enrollment flow. A stolen token can be used by someone with network access to attempt enrollment, so monitor CSR activity and remove credentials promptly when enrollment is complete.

Tokens do not replace long-term identity management. After bootstrap, kubelet uses its client certificate to authenticate. Rotate or revoke credentials according to the cluster's certificate policy, and audit nodes that were authorized during the token's lifetime.
