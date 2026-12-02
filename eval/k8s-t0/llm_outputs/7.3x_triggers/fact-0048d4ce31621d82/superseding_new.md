---
title: Bootstrap discovery data for kubeadm
content_type: concept
---

A joining node needs enough information to find the API server and verify that it is talking to the intended cluster. Kubeadm supports a discovery document for this bootstrap step. The document contains cluster connection details and a CA public key, while a short-lived bootstrap token can authenticate the initial request. Together, these values let a node retrieve trusted cluster information before it has a permanent identity.

## Discovery flow

When you run `kubeadm join`, provide the control-plane endpoint and a bootstrap token, then select a discovery method. Token discovery uses the `cluster-info` ConfigMap. The joining node reads the ConfigMap, checks its signature using the token, and validates the advertised CA data against the configured trust information. This design helps avoid accepting connection details supplied by an untrusted network.

Kubernetes v1.21 moves the `cluster-info` ConfigMap from `kube-public` to the `kube-discovery` namespace. Configure discovery clients and any automation that reads or updates the ConfigMap to use `kube-discovery` for clusters on that release. The namespace is part of the object reference; looking up the old namespace can make discovery appear unavailable even while the ConfigMap is present.

A token based join has this general form:

```bash
kubeadm token create --ttl 30m --print-join-command
```

The command prints a join command that includes the API endpoint and token. Treat the printed token as a credential. Use a short lifetime, share it only with the node being enrolled, and remove or allow it to expire after use. A token does not replace certificate authority validation; discovery still needs to establish that the API server certificate belongs to the expected cluster.

## Inspecting the ConfigMap

An administrator can inspect the public discovery data with:

```bash
kubectl -n kube-discovery get configmap cluster-info -o yaml
```

The `kubeadm join` workflow normally maintains this data. Avoid editing the ConfigMap by hand unless you understand the signature and CA fields expected by the client. A malformed or stale record can prevent new nodes from joining, and changing endpoint information without matching the live API server can direct clients to the wrong address.

The ConfigMap is intended for bootstrap discovery and does not contain the CA private key. Keep that private key protected on the control plane. The CA certificate and its public fingerprint are not secret in the same way, but clients must still compare them with a trusted value when using file-based discovery.

## Discovery alternatives and troubleshooting

For environments where a token-based public record is unsuitable, kubeadm also supports file-based discovery. An administrator can publish a discovery file over HTTPS or provide it locally, with the CA bundle and endpoint included. The transport and trust configuration must be consistent; disabling certificate verification to work around a failed join removes an important security check.

If a join fails, confirm that the endpoint resolves from the new node, that firewalls permit access to the API server, and that the token has not expired. Check that `cluster-info` exists in `kube-discovery`, then verify that the token and discovery data correspond to the same cluster. Also compare the node's clock with the control plane: significant time skew can interfere with token validity. After correcting the cause, retry with a fresh short-lived token rather than reusing credentials whose status is uncertain.
