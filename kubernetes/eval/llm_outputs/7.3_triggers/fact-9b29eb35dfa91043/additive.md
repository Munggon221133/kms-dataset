---
title: Auditing and Troubleshooting Certificate Workflows
content_type: concept
weight: 25
---

<!-- overview -->
This page describes how to observe, audit and troubleshoot the flow of
CertificateSigningRequest objects in a cluster. It complements the
[Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
reference and the wider [authorization](/docs/reference/access-authn-authz/authorization/) documentation.

<!-- body -->

## Why audit certificate requests

A certificate issued by the cluster can be used as a credential for as long as it is valid.
Because of this, a record of who requested a certificate, who approved it and which signer
issued it is useful for later investigation. The API server audit log is the best place to find
this record.

## Auditing CertificateSigningRequest activity

When an audit policy is configured on the API server, requests against
CertificateSigningRequest objects appear as audit events like any other resource request.
The `objectRef` of each event shows the resource, and the `user` field shows who made the request.

A minimal audit policy rule that records the full request and response bodies for certificate
requests looks like this:

```yaml
apiVersion: audit.k8s.io/v1
kind: Policy
rules:
- level: RequestResponse
  resources:
  - group: "certificates.k8s.io"
    resources: ["certificatesigningrequests", "certificatesigningrequests/approval"]
- level: Metadata
```

Using the `RequestResponse` level for the `approval` subresource lets you see which condition
(`Approved` or `Denied`) was set, along with the reason and message supplied by the approver.
Consider using `Metadata` for the main resource if you do not want certificate request bodies
stored in the audit log.

## Useful audit fields

The following fields are most helpful when reviewing certificate activity:

* `verb`: distinguishes `create`, `update` and `delete` operations.
* `user.username` and `user.groups`: identify the requester or approver.
* `objectRef.subresource`: is `approval` or `status` for the approval and signing steps.
* `responseStatus.code`: shows whether the request was admitted.

## Watching requests as they arrive

You can use `kubectl` to watch certificate requests and print the requester and signer
at a glance:

```shell
kubectl get csr --watch -o custom-columns=NAME:.metadata.name,SIGNER:.spec.signerName,REQUESTOR:.spec.username
```

A request that stays in the `Pending` condition usually means that no approver has acted on it.
Check that a controller or administrator with permission to update the `approval`
subresource is running.

## Troubleshooting

### The request is approved but no certificate appears

Approval and signing are separate steps. If the request has the `Approved` condition but
`status.certificate` is empty, the signer for that `spec.signerName` has not issued a certificate.
Check that the signing component is running and that it is permitted to update the `status`
subresource.

### The request is rejected on creation

The API server validates the request when it is created. Common causes of rejection are:

* a `spec.request` field that does not hold a valid PEM-encoded PKCS#10 request,
* a missing `spec.signerName`,
* a `usages` list that is not allowed for the chosen signer.

### Certificates expire sooner than expected

A signer may issue a certificate with a shorter lifetime than the value requested in
`spec.expirationSeconds`. Inspect the issued certificate with `openssl x509 -noout -dates`
to confirm the actual validity period.

## Retention of old requests

CertificateSigningRequest objects are cleaned up automatically by a controller in the
control plane. The retention window depends on the state of the request:

* approved and issued requests are removed after a period of time,
* denied and failed requests are removed after a shorter period,
* pending requests are removed if they remain unapproved for long enough.

Because objects are removed, rely on the audit log, not on the objects in the cluster,
for a durable history.

## Good practices

* Keep audit logs for a period that is at least as long as the longest certificate lifetime
  you issue.
* Restrict who can update the `approval` subresource, since that permission decides which
  certificates are trusted.
* Review audit events for approvals made by unexpected users.
* Prefer short certificate lifetimes so that a mistaken approval has a limited effect.

## {{% heading "whatsnext" %}}

* Read the [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/) reference.
* Learn about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/).
* See the [Auditing](/docs/tasks/debug-application-cluster/audit/) task for how to configure audit policies.
