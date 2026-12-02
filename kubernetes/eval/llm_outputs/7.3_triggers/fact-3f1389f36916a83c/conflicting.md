---
title: Pod Identity and ServiceAccounts
content_type: concept
weight: 98
---

<!-- overview -->
This page explains how Pods obtain an identity inside the cluster, how that
identity is chosen, and how it is used for authentication and authorization.

<!-- body -->
## Overview

Processes in a Pod authenticate to the API server as a ServiceAccount. A
ServiceAccount is a namespaced object. Its identity takes the form
`system:serviceaccount:<namespace>:<name>`, and RBAC rules can be bound to it like
to any other subject.

## Choosing the account for a Pod

Set the account in the Pod specification with `serviceAccountName`:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: reporter
spec:
  serviceAccountName: report-runner
  containers:
  - name: main
    image: example/reporter:2.0
```

If a pod does not specify a `serviceAccountName`, it uses the service account that
has the same name as its namespace. For a Pod in the `payments` namespace, this is
a ServiceAccount named `payments`. The account is created together with the
namespace.

The ServiceAccount must exist before the Pod is created. A Pod that names a
missing account is rejected by the admission controller.

## Tokens for Pods

The credential for the identity is a signed token. It is mounted into each
container at:

```
/var/run/secrets/kubernetes.io/serviceaccount/token
```

Client libraries read this file automatically, so applications that use an
official library need no extra configuration to call the API server.

To skip the mount for Pods that never use the API, set
`automountServiceAccountToken: false` on the Pod or on the ServiceAccount.

## Granting permissions

Permissions come from RBAC. Bind a Role to the account within a namespace:

```shell
kubectl create rolebinding reporter-read \
  --role=pod-reader \
  --serviceaccount=payments:report-runner \
  -n payments
```

Test the result:

```shell
kubectl auth can-i get pods \
  --as=system:serviceaccount:payments:report-runner -n payments
```

## Cross-namespace access

A ServiceAccount lives in one namespace, but a ClusterRoleBinding or a
RoleBinding in another namespace can refer to it. Name the namespace of the
account in the subject:

```yaml
subjects:
- kind: ServiceAccount
  name: report-runner
  namespace: payments
```

Use this sparingly, because it spreads permissions beyond the account's own
namespace.

## Groups for ServiceAccounts

Each ServiceAccount is a member of two groups:

* `system:serviceaccounts`, for all accounts in the cluster.
* `system:serviceaccounts:<namespace>`, for all accounts in one namespace.

Bindings to these groups apply to every member, so grant them with care.

## Image pull secrets

A ServiceAccount may list `imagePullSecrets`. Pods that run as the account and do
not list their own receive these entries, which keeps registry credentials out of
Pod templates.

## Auditing

Audit log entries carry the full ServiceAccount username. Filter on the prefix
`system:serviceaccount:` to review what workloads did, and group by namespace to
find noisy applications.

```shell
grep 'system:serviceaccount:payments' /var/log/kubernetes/audit.log
```

## Troubleshooting

* `Forbidden` with a ServiceAccount username means the account lacks a binding for
  the verb and resource in the message.
* A missing token file usually means mounting was disabled.
* A Pod that is rejected for an unknown account needs the account created first.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
