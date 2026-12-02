---
title: Certificate Signing Request Lifecycle
content_type: concept
weight: 45
---

<!-- overview -->

The Kubernetes certificates API lets clients request X.509 certificates from a
signer. This page describes the life of a CertificateSigningRequest (CSR), the
signer names you can use, and the controller manager options that influence how
long issued certificates are valid.

<!-- body -->

## Stages of a request

A CertificateSigningRequest passes through three stages:

1. **Creation.** A client submits a CSR object that contains a PEM-encoded
   PKCS#10 request in `spec.request`, together with the `signerName` and the
   requested `usages`.
2. **Approval.** An authorized user or controller approves or denies the
   request. A request that is denied or left pending is never signed.
3. **Issuance.** The signer issues the certificate and writes it to
   `status.certificate`. The client reads it back from the object.

You can follow the stages with `kubectl`:

```shell
kubectl get csr
kubectl certificate approve my-app
kubectl get csr my-app -o jsonpath='{.status.certificate}' | base64 --decode > my-app.crt
```

## Choosing a signer name

The `signerName` field states which signer should handle the request. Commonly
used names include:

* `kubernetes.io/kube-apiserver-client` for certificates that authenticate to
  the API server as a client.
* `kubernetes.io/kubelet-serving` for the serving certificates of kubelets.
* `kubernetes.io/legacy-unknown` for requests that do not state a purpose. This
  name carries no guarantees about trust or about the content of the issued
  certificate.

Pick the most specific name that matches your purpose. The signer may refuse
usages or subject fields that do not fit the name.

## Controlling certificate lifetime

Certificates issued by the built-in signer are valid for one year by default.
The controller manager flag `--cluster-signing-duration` sets the default
lifetime for all of them:

```shell
kube-controller-manager --cluster-signing-duration=720h ...
```

A request can ask for a shorter lifetime through the `expirationSeconds` field,
but it cannot ask for a longer lifetime than the signer allows. The signer
issues the shorter of the requested duration and its own limit. Very short
lifetimes are best avoided; a certificate that expires within a few minutes can
fail validation on hosts with a small clock difference.

## Issuing certificates for workloads

A typical flow for an application that needs a serving certificate is:

1. Generate a private key and a signing request on the machine that will use
   the certificate. The private key never leaves that machine.
2. Wrap the request in a CertificateSigningRequest manifest and apply it.
3. Have an administrator review and approve it.
4. Download the issued certificate and configure the application.

Keep the private key out of the cluster. Only the signing request is uploaded to
the API server.

## Rotation

Certificates expire, so plan rotation before they do. For long-running
workloads, repeat the request flow before the expiry date and reload the
application with the certificate it receives. Automating this step with a small
controller or a scheduled job reduces the chance of an outage caused by an
expired certificate.

To check when a certificate expires:

```shell
openssl x509 -in my-app.crt -noout -enddate
```

## Cleaning up

CertificateSigningRequest objects are removed by the controller manager after a
retention period, depending on their state. Approved and issued requests are
removed after one hour, pending requests after 24 hours, and denied or failed
requests after one hour. You do not normally need to delete them by hand, but you
can do so with `kubectl delete csr`.

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/).
* Read [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* See the [CertificateSigningRequest API reference](/docs/reference/kubernetes-api/authentication-resources/certificate-signing-request-v1/).
