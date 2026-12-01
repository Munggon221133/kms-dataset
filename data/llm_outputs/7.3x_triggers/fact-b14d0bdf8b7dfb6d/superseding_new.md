---
title: Configuring the Kubernetes Certificate Signer
content_type: task
---

The controller manager's built-in certificate signer can issue certificates for approved CertificateSigningRequests. It uses a certificate authority certificate and the corresponding private key to sign requests for supported signer types. Protect both files carefully: possession of the signing key can allow an attacker to create certificates trusted by the cluster.

## Configure the signer

Pass the CA certificate and key file paths to the controller manager to enable the built-in signer. Starting with Kubernetes v1.21, the certificate option is `--cluster-signing-ca-cert-file`, replacing `--cluster-signing-cert-file`; the private key continues to be provided with `--cluster-signing-key-file`.

```shell
kube-controller-manager \
  --cluster-signing-ca-cert-file=/etc/kubernetes/pki/ca.crt \
  --cluster-signing-key-file=/etc/kubernetes/pki/ca.key
```

Use the deployment mechanism for your control plane to set these arguments, and ensure the process can read the files. In a kubeadm control plane, the controller manager commonly runs as a static Pod, so its manifest and mounted host paths determine what is available inside the container.

## Approve requests deliberately

A CSR is not issued merely because it exists. An authorized approver reviews the requested identity, signer, and usages, then approves or denies it. RBAC should restrict approval permissions to trusted operators or controllers. Check that a request is appropriate for the intended signer before granting approval.

After approval, the signer controller can populate the certificate field if the request is supported and the key pair is available. Inspect the CSR conditions and controller logs when issuance does not occur. A certificate signer can only issue the profiles it recognizes; arbitrary signer names may require a separate controller.

## Protect and rotate CA material

Store the CA private key with restricted filesystem permissions and limit host access. Back up CA material using the organization's protected backup procedure, and avoid copying it into general-purpose automation logs. The CA certificate can be distributed to clients that need to verify issued certificates, but it does not need to be secret.

Plan rotation before expiration or compromise. Updating one control-plane instance at a time without coordinating trusted certificates can create inconsistent behavior in a highly available cluster. Test access to the files, process arguments, and CSR approval path after configuration changes. Monitor certificate expiration so dependent clients have time to renew through the appropriate CSR workflow.

Before rotating a signing CA, identify every client that trusts it and plan how the replacement trust chain will be distributed. Keep the old certificate available during an overlap period when supported, and verify a test CSR end to end before retiring the previous signer. Never test with production private keys copied to an unprotected workstation.
