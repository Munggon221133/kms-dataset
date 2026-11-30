---
title: Granting Access to Certificate Workflows
content_type: concept
weight: 26
---

<!-- overview -->
This page shows how to grant users and controllers the permissions they need to work
with certificates issued by the cluster. It covers the roles used by requesters,
approvers and signers, and gives examples that you can adapt.

<!-- body -->

## Overview of roles

Three kinds of actor take part in a certificate workflow:

* a **requester**, who creates a CertificateSigningRequest and reads the result,
* an **approver**, who decides whether a request should be issued,
* a **signer**, which issues the certificate and writes it to the request status.

Each actor needs a different set of permissions. Grant only what each actor requires.

## API group and resource names

CertificateSigningRequests belong to the `csr.k8s.io` API group. In RBAC rules, use this group
together with the resource name `certificatesigningrequests`. The `approval` and `status`
subresources are written as `certificatesigningrequests/approval` and
`certificatesigningrequests/status`.

The group is also the first part of the `apiVersion` in manifests:

```yaml
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: example-request
spec:
  signerName: example.com/serving
  request: <base64-encoded PKCS#10 request>
  usages:
  - digital signature
  - server auth
```

## Permissions for a requester

A requester needs to create requests and read them back:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-requester
rules:
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["create", "get", "list", "watch"]
```

## Permissions for an approver

An approver reads requests and updates the `approval` subresource. It must also hold
the `approve` verb on the `signers` resource for the signer it handles:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-approver
rules:
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests/approval"]
  verbs: ["update"]
- apiGroups: ["csr.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/serving"]
  verbs: ["approve"]
```

## Permissions for a signer

A signer reads requests, writes the issued certificate to the `status` subresource, and
holds the `sign` verb on the `signers` resource:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-signer
rules:
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["csr.k8s.io"]
  resources: ["certificatesigningrequests/status"]
  verbs: ["update"]
- apiGroups: ["csr.k8s.io"]
  resources: ["signers"]
  resourceNames: ["example.com/serving"]
  verbs: ["sign"]
```

## Binding the roles

Bind each role to the user, group or service account that performs the work. For example,
to give a service account the approver role:

```shell
kubectl create clusterrolebinding csr-approver-binding \
  --clusterrole=csr-approver \
  --serviceaccount=kube-system:csr-approver
```

Use a `RoleBinding` instead of a `ClusterRoleBinding` only if the resources are namespaced.
CertificateSigningRequests are cluster-scoped, so a `ClusterRoleBinding` is the usual choice.

## Checking permissions

Use `kubectl auth can-i` to confirm that a subject has the expected access:

```shell
kubectl auth can-i update certificatesigningrequests/approval \
  --as=system:serviceaccount:kube-system:csr-approver
```

The command prints `yes` or `no`. If the answer is `no` for a subject that should have
access, check the role and binding, and verify that the `apiGroups` field lists the
group exactly as written above.

## Good practices

* Give approver permissions to as few subjects as possible.
* Scope the `approve` and `sign` verbs to named signers with `resourceNames`.
* Keep requester, approver and signer permissions on separate subjects where practical.
* Review bindings regularly to confirm that they match your intended access model.

## {{% heading "whatsnext" %}}

* Read about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/).
* Read the [Authorization Overview](/docs/reference/access-authn-authz/authorization/).
