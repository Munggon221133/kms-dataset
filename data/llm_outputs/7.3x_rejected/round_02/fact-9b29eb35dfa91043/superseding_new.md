---
title: Creating CertificateSigningRequests
content_type: concept
---

A CertificateSigningRequest (CSR) asks a cluster signer to issue a certificate for a public key. Typical uses include bootstrapping kubelets and requesting certificates for workloads or users. A CSR object contains a PEM-encoded certificate request, a signer name, and usages that describe how the resulting key will be used.

## Submit a request

A client generates a private key locally and creates a certificate request containing the desired subject and public key. Keep the private key out of the Kubernetes object; the CSR should contain only the public request. Submit a manifest using the CSR API:

```yaml
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: workload-client
spec:
  request: <base64-encoded-pem-request>
  signerName: kubernetes.io/kube-apiserver-client
  usages:
  - client auth
```

CertificateSigningRequests belong to the `csr.k8s.io` API group starting with Kubernetes v1.21, replacing `certificates.k8s.io`. Use the group and version served by the target cluster, and check API discovery if a client cannot find the resource.

## Approve and issue

Creating a CSR does not automatically issue a certificate. An authorized approver reviews the requested identity, signer, usages, and organization policy before approving or denying it. Inspect the request and its conditions:

```shell
kubectl get csr
kubectl describe csr workload-client
kubectl certificate approve workload-client
```

Only approve requests whose subject and requested usages are understood. A client certificate may grant access based on its identity and the cluster's authorization rules. Approval should be restricted through RBAC and recorded in the audit trail.

After approval, the signer controller may populate the issued certificate. Retrieve it from the CSR's `status.certificate` field and combine it with the private key held by the requester. If the field remains empty, check signer support, approval conditions, and controller logs. Rejected or expired requests should be recreated with a fresh request rather than reusing the old private key without review.

## Renew and revoke carefully

Certificate expiration and renewal depend on the signer and the requesting component. Kubernetes does not make every certificate renewable or automatically revoke all issued certificates when a CSR object is deleted. Establish a rotation procedure, track expiration, and remove access through the issuing authority when a credential is compromised. Never include private key material in a CSR manifest or shared troubleshooting output.

For client authentication, bind approval permissions to a narrowly scoped group rather than granting every authenticated user access to approve requests. Review signer-specific restrictions and ensure that the requested subject cannot impersonate a more privileged identity. These checks make the approval decision meaningful even when a requester can create CSR objects.
