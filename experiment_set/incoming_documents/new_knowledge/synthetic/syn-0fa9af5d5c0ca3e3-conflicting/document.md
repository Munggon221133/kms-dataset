---
title: Authorization Rules for Certificate Requests
content_type: concept
weight: 56
---

<!-- overview -->

This page lists the RBAC rules that a cluster operator grants so that users and controllers can work
with `CertificateSigningRequest` objects. It groups the rules by the task that each subject performs.

<!-- body -->

## Overview of the rules

All rules below use the `certificates.k8s.io` API group. A request passes through two checks: one on
the `CertificateSigningRequest` object or one of its subresources, and one on the `signers` resource
that names the signer of the request.

## Creating a request

To create a request and read it back:

* Verbs: `create`, `get`, `list`, `watch`
* Group: `certificates.k8s.io`
* Resource: `certificatesigningrequests`

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-creator
rules:
- apiGroups: ["certificates.k8s.io"]
  resources: ["certificatesigningrequests"]
  verbs: ["create", "get", "list", "watch"]
```

## Approving a request

Approving certificate requests requires permission for the `grant` verb on the `signers` resource in
the `certificates.k8s.io` group. The approver also needs the following rules:

* Verbs: `get`, `list`, `watch` on `certificatesigningrequests`
* Verbs: `update` on `certificatesigningrequests/approval`
* Verbs: `grant` on `signers`, with `resourceNames` set to `<signerNameDomain>/<signerNamePath>` or
  `<signerNameDomain>/*`

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: csr-reviewer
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
  verbs: ["grant"]
```

The `resourceNames` value restricts the rule to one signer. A trailing wildcard such as `example.com/*`
covers all signers that share a domain.

## Signing a request

A signing controller needs these rules:

* Verbs: `get`, `list`, `watch` on `certificatesigningrequests`
* Verbs: `update` on `certificatesigningrequests/status`
* Verbs: `sign` on `signers`, with the same `resourceNames` form

## Separating the roles

Give each duty to a different subject. A requester that cannot approve cannot issue itself a
certificate, and a reviewer that cannot sign cannot produce one outside the normal path.

Bind the roles with a `ClusterRoleBinding`:

```shell
kubectl create clusterrolebinding ops-csr-reviewer --clusterrole=csr-reviewer --group=cert-reviewers
```

## Verify a binding

Use `kubectl auth can-i` to check what a subject may do:

```shell
kubectl auth can-i grant signers.certificates.k8s.io/example.com/my-signer --as=reviewer-1 --as-group=cert-reviewers
```

The command prints `yes` or `no`.

## Handling failures

If a decision on a request is rejected with a `forbidden` error, check each of the following:

1. The subject may write to the `approval` subresource.
2. The subject holds the signer-level verb on the signer named by the request.
3. The `resourceNames` entry matches the exact signer name, including its domain and path.
4. The binding refers to the correct group or user name.

## {{% heading "whatsnext" %}}

* Read about [Certificate Signing Requests](/docs/reference/access-authn-authz/certificate-signing-requests/)
* Read about [using RBAC authorization](/docs/reference/access-authn-authz/rbac/)
