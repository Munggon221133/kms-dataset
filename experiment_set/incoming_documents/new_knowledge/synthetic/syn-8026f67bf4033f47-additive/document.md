---
title: Verify and Troubleshoot the Built-in Certificate Signer
content_type: task
weight: 40
---

<!-- overview -->
This page shows how to check that the built-in signer of the controller manager
is working, and how to diagnose the most common reasons why a
CertificateSigningRequest (CSR) stays unsigned.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

* You must be able to view the manifest or command line of the
  `kube-controller-manager` on a control plane node.
* The built-in signer must already be set up as described in
  [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/).

<!-- steps -->

## Check that the signer is configured

The built-in signer only runs when the controller manager is started with the
`--cluster-signing-cert-file` and `--cluster-signing-key-file` flags. On a
cluster created with kubeadm, the controller manager runs as a static Pod, so
you can inspect its command line:

```shell
sudo grep cluster-signing /etc/kubernetes/manifests/kube-controller-manager.yaml
```

The output lists the flags together with the paths of the files they use. If
nothing is printed, no signer is configured and CSRs will never be issued.

## Check that the files are readable

The controller manager process must be able to read both files. If it runs in a
container, the directory that holds them must be mounted into the Pod. A
typical failure is a key file that exists on the host but is not part of the
`volumeMounts` of the controller manager Pod.

To confirm, look at the logs of the controller manager:

```shell
kubectl logs -n kube-system kube-controller-manager-<node-name> | grep -i signer
```

Messages that mention a missing or unreadable file point to a wrong path or a
missing mount.

## Understand the signer names

A CSR is only handled by the built-in signer if its `spec.signerName` field
matches one of the signers that the controller manager implements. The
controller manager signs requests for these signer names:

* `kubernetes.io/kube-apiserver-client`
* `kubernetes.io/kube-apiserver-client-kubelet`
* `kubernetes.io/kubelet-serving`

A CSR for any other signer name is left untouched, even if the cert and key
flags are set correctly. This is a common reason for a request that stays in
the `Approved` state without a certificate.

Use the following command to see the signer name and the condition of each
request:

```shell
kubectl get csr -o custom-columns=NAME:.metadata.name,SIGNER:.spec.signerName,CONDITION:.status.conditions[*].type
```

## Approved but not issued

A request that is `Approved` but has an empty `status.certificate` field has
passed approval, but signing did not happen. Work through this list:

1. Confirm that the signer flags are present, as shown above.
2. Confirm that the certificate and key belong together. A mismatched pair
   causes signing to fail. You can compare the modulus of both files with
   `openssl`:

   ```shell
   openssl x509 -noout -modulus -in ca.crt | openssl md5
   openssl rsa -noout -modulus -in ca.key | openssl md5
   ```

   Both commands must print the same digest.
3. Check the validity period of the CA certificate. The built-in signer does
   not issue a certificate that would outlive its CA.
4. Check the controller manager logs for errors from the signing controller.

## Limit the lifetime of issued certificates

The lifetime of issued certificates is controlled by the
`--cluster-signing-duration` flag of the controller manager. It applies to all
certificates that the built-in signer issues. A request can ask for a shorter
lifetime, but the signer never issues a certificate that is valid for longer
than this duration.

For example, to issue certificates that are valid for 24 hours:

```shell
kube-controller-manager --cluster-signing-duration=24h ...
```

{{< note >}}
Short lifetimes are useful for test clusters, but make sure that components
which rely on rotation, such as the kubelet, are configured to renew
certificates before they expire.
{{< /note >}}

## Use an external signer instead

If you do not want the controller manager to hold the CA key, omit the signing
flags and run a separate signer that watches CSR objects, signs approved
requests and writes the result back to `status.certificate`. Such a signer
should use its own signer name, so that it does not compete with the built-in
implementation.

When you operate an external signer, restrict which users are allowed to call
the `sign` verb on the `signers` resource for that name by using RBAC. This
keeps the signing permission separate from the permission to approve requests.

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
* Read [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
* Read [Configure Certificate Rotation for the Kubelet](/docs/tasks/tls/certificate-rotation/)
