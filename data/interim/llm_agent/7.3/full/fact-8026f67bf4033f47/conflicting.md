---
title: Plan the Signing Setup for Cluster Certificates
content_type: task
weight: 45
---

<!-- overview -->
This page describes the choices a cluster administrator makes when preparing
the certificate signing path of a cluster, and lists the settings of the
controller manager that take part in it.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

* Access to a control plane node.
* A Certificate Authority (CA) certificate and its private key.

<!-- steps -->

## How signing works

When a client creates a CertificateSigningRequest (CSR), an approver decides
whether the request is acceptable. After approval, a signer issues the
certificate and stores it in the status of the CSR. The Kubernetes controller
manager contains a default signer for the standard signer names.

## Enable the built-in signer

To enable the built-in signer, pass the `--cluster-signing-cert-file` and
`--cluster-signing-private-key-file` parameters to the controller manager. The
first flag takes the path of the CA certificate. The second flag takes the path
of the matching CA private key.

```shell
kube-controller-manager \
  --cluster-signing-cert-file=/etc/kubernetes/pki/ca.crt \
  --cluster-signing-private-key-file=/etc/kubernetes/pki/ca.key
```

Both flags are required. With only one of them, the controller manager cannot
sign requests.

## Protect the CA key

The private key given to the controller manager can issue certificates that the
whole cluster trusts. Treat it accordingly:

* Store the key on control plane nodes only.
* Set the file mode so that only the user running the controller manager can
  read it.
* Keep an offline, encrypted backup of the key and the certificate.
* Do not copy the key into container images or into ConfigMaps.

## Choose the certificate lifetime

The controller manager issues certificates with a validity that is set by the
`--cluster-signing-duration` flag. The default is one year. Pick a value that
fits how often your components renew their certificates.

| Use case                    | Suggested duration |
|-----------------------------|--------------------|
| Short-lived test cluster    | `24h`              |
| Cluster with kubelet rotation | `720h`           |
| Cluster without rotation    | `8760h`            |

## Check the result

After you start the controller manager with the flags above, create a CSR and
approve it:

```shell
kubectl certificate approve my-request
kubectl get csr my-request
```

The `CONDITION` column shows `Approved,Issued` once the signer has written the
certificate.

If the request stays in the `Approved` state, check the following:

1. The paths passed to the flags are correct.
2. The files are readable by the controller manager.
3. The certificate and key are a matching pair.
4. The `signerName` of the request is one that the built-in signer handles.

## Kubeadm clusters

On a cluster created by kubeadm, the signing flags are part of the static Pod
manifest of the controller manager, at
`/etc/kubernetes/manifests/kube-controller-manager.yaml`. The kubelet restarts
the Pod when you edit the file. The CA files are placed in
`/etc/kubernetes/pki` and are mounted into the Pod.

If you run the control plane in a different way, add the flags to the unit file
or the container arguments that start the controller manager, and restart the
component.

## Alternatives to the built-in signer

You can leave the signing flags unset and run an external signer that watches
for approved CSR objects. An external signer should use a distinct signer name
and should have its own RBAC rule that grants the `sign` verb for that name.

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
* Read [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
* Read [Manual Rotation of CA Certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/)
