---
title: Authorize certificate signing requests
content_type: concept
---

A CertificateSigningRequest (CSR) lets a client ask the Kubernetes API to sign a certificate for a specific purpose. The requester creates a CSR object containing a PEM-encoded request, and an authorized administrator or approver reviews whether the requested identity is appropriate. Approval is separate from signing: the signing controller issues a certificate only after the request has been approved and matches a supported signer.

## Review a request

List pending requests and inspect the requested subject and signer:

```bash
kubectl get csr
kubectl describe csr node-bootstrap
kubectl get csr node-bootstrap -o yaml
```

Check the request's `spec.signerName`, expiration setting, usages, and decoded certificate request before granting approval. A valid CSR proves possession of the corresponding private key, but it does not prove that the requester is entitled to the identity in the subject. Apply the cluster's identity and enrollment policy before approving a request.

Starting with Kubernetes v1.21, the RBAC permission for granting CSR approval uses the `authorize` verb instead of `approve` on the `signers` resource in the `certificates.k8s.io` API group. Scope the permission to a specific signer when possible. A broad rule over all signers may allow an identity to authorize certificates with privileges beyond its intended role.

An example role binding a reviewer identity to a signer permission can be expressed as:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: node-csr-reviewer
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["signers"]
  resourceNames: ["kubernetes.io/kubelet-serving"]
  verbs: ["authorize"]
```

Bind the ClusterRole to a trusted group using a ClusterRoleBinding. Review the exact API resource and verb names supported by the target Kubernetes release, and test the authorization with `kubectl auth can-i` before delegating the role.

## Approve or deny with kubectl

After review, an authorized operator can approve or deny a CSR:

```bash
kubectl certificate approve node-bootstrap
kubectl certificate deny node-bootstrap
```

The command updates the request's approval conditions; it does not create the client's private key or make an invalid request safe. The signing controller processes eligible approved requests and places an issued certificate in `status.certificate`. If the field remains empty, inspect the signer name, usages, approval condition, and controller logs.

## Handle issued certificates

The client retrieves the signed certificate from the CSR object and stores it alongside its private key. Certificates have a finite lifetime and should be renewed before expiry. Delete completed requests according to the cluster's retention policy because CSR objects can expose identity metadata and accumulate over time. Never approve every pending request automatically unless a dedicated controller validates the requester, signer, and requested subject against a trusted policy.
