---
title: Delegating Certificate Management With RBAC
content_type: concept
weight: 55
---

<!-- overview -->

This page describes how to split the work around `CertificateSigningRequest` objects between
several roles, so that the person who requests a certificate, the person who reviews it and the
component that signs it each hold only the permissions they need.

<!-- body -->

## The three duties

Handling a certificate request involves three separate duties:

* **Requesting**: creating the `CertificateSigningRequest` and reading back the issued certificate.
* **Approving**: reviewing the request and recording a decision on it.
* **Signing**: producing the certificate and writing it to the status of the request.

Kubernetes RBAC lets you give each duty to a different subject. Keeping them apart means that no single
account can ask for a certificate, approve its own request and sign it.

## Permissions for requesters

A requester needs to create requests and read them back:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-requester
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["create", "get", "list", "watch"]
```

Requesters do not need any permission on the `signers` resource.

## Permissions for approvers

An approver reads requests, writes to the `approval` subresource, and needs permission on the signer
that the request names. Approving certificate requests requires permission for the `approve` verb on
the `signers` resource in the `certificates.k8s.io` group.

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-approver
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests/approval"]
  verbs: ["update"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/my-signer"]
  verbs: ["approve"]
```

## Limiting an approver to one signer

The `resourceNames` field narrows the permission to a particular signer. Use it to let a team approve
requests for their own signer and no other. A wildcard form such as `example.com/*` covers every signer
under one domain.

Without a matching `resourceNames` entry, the API server rejects the decision even if the approver may
write to the `approval` subresource. This check is separate from the check on the subresource, so both
must pass.

## Permissions for signers

A signing controller reads requests and writes the issued certificate to the `status` subresource:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-signer
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests/status"]
  verbs: ["update"]
- apiGroups: ["certificates.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/my-signer"]
  verbs: ["sign"]
```

## Binding the roles

Bind each role to the subject that performs the duty. For example:

```shell
kubectl create clusterrolebinding ops-csr-approver --clusterrole=csr-approver --group=cert-reviewers
```

Use a group rather than individual accounts when several people share the duty. The group membership
is then managed by your identity provider.

## Checking what a subject may do

Before you rely on a binding, test it with `kubectl auth can-i`:

```shell
kubectl auth can-i approve signers.certificates.k8s.io/example.com/my-signer --as=reviewer-1 --as-group=cert-reviewers
```

The command prints `yes` or `no`. Run it for each duty to confirm that the roles are separated as you
intended.

## Audit trail

Decisions on requests are recorded as conditions in the status of the object, with the user who made
the decision. If you enable [auditing](/docs/tasks/debug-application-cluster/audit/), the API server also logs
each call to the `approval` subresource. Together they give you a record of who reviewed which request.

## {{% heading "whatsnext" %}}

* Read about [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
* Read about [using RBAC authorization](/docs/reference/access-authn-authz/rbac/)
* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/)
