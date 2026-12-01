---
title: Configure node identity for authorization
content_type: concept
---

The Node authorizer evaluates API requests made by kubelets. It limits a node's access to objects related to the Pods scheduled on that node and to resources needed for node operation. This reduces the risk that a compromised kubelet can read credentials or configuration belonging to unrelated workloads.

## Identify a kubelet

A kubelet authenticates with a username of the form `system:node:<nodeName>` and belongs to the `system:kubelets` group in Kubernetes v1.21, replacing `system:nodes`. The node name in the username must match the Node object name registered with the API server. A mismatch can prevent the Node authorizer from associating the authenticated client with its node.

The kubelet normally obtains a client certificate through TLS bootstrapping. The API server must be configured to trust the issuing CA and use the Node authorizer in its authorization chain. A common configuration combines Node authorization with the NodeRestriction admission plugin, which limits changes a kubelet can make to its own Node and Pod objects.

## Configure and verify access

Check the API server flags and authentication configuration managed by your distribution. For kubeadm clusters, inspect the API server static Pod manifest and the kubelet client configuration rather than editing a generated certificate by hand. The user identity appears in API audit records and can be checked by reviewing the certificate subject.

A cluster administrator can test an authorization decision with an impersonated identity in a controlled environment:

```bash
kubectl auth can-i get pods \
  --as=system:node:worker-1 \
  --as-group=system:kubelets
```

The check depends on the authorizer configuration and does not prove that a live certificate is valid. Also verify the Node object name, certificate rotation, and kubelet logs. A kubelet may register but fail to read a required Secret or ConfigMap if its identity is not recognized correctly.

## Protect node credentials

Do not copy one kubelet client certificate to multiple nodes. Each node should have its own identity so authorization remains scoped and certificate rotation can be managed independently. Protect the kubelet configuration and private key on the host, and monitor certificate expiration and CSR activity.

If a node is compromised, revoke or rotate its credentials and remove the Node object according to the incident procedure. Review audit logs for requests made with the node identity. Keep Node authorization and admission controls enabled as intended by the cluster design; broadening node permissions to resolve a single denied request can expose data from unrelated workloads.
