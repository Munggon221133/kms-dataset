---
title: Service Account Hygiene for Workloads
content_type: concept
weight: 97
---

<!-- overview -->
This page collects practices for assigning ServiceAccounts to workloads and
limiting what they can do. It builds on
[Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/)
and [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).

<!-- body -->
## Overview

Every Pod runs as a ServiceAccount. If a pod does not specify a
`serviceAccountName`, it uses the `default` service account of its namespace.
Because many workloads share that account, any permission granted to it reaches
all of them. The practices below reduce that exposure.

## Create one ServiceAccount per application

Give each application its own ServiceAccount and grant only what it needs:

```shell
kubectl create serviceaccount billing-worker -n payments
```

Reference it in the Pod template:

```yaml
spec:
  serviceAccountName: billing-worker
  containers:
  - name: worker
    image: example/billing:1.0
```

Separate accounts make audit logs easier to read, since each request is
attributed to a specific application, and they allow permissions to be removed
for one workload without affecting others.

## Keep the default account unprivileged

Avoid binding roles to the `default` ServiceAccount. A quick check lists every
binding in a namespace that names it:

```shell
kubectl get rolebindings,clusterrolebindings --all-namespaces -o wide | grep default
```

Review each hit. If a workload needs permissions, create a dedicated account for
that workload.

## Disable token mounting when it is not needed

Many Pods never call the API server. For these, turn off automatic mounting of
the token, either on the ServiceAccount:

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: static-site
automountServiceAccountToken: false
```

or on the Pod, which takes precedence over the ServiceAccount setting:

```yaml
spec:
  automountServiceAccountToken: false
```

Without a mounted token, a compromised container has no credential to use against
the API server.

## Check what an account can do

The `can-i` subcommand tests permissions on behalf of a ServiceAccount:

```shell
kubectl auth can-i list secrets \
  --as=system:serviceaccount:payments:billing-worker -n payments
```

To list everything an account may do in a namespace:

```shell
kubectl auth can-i --list \
  --as=system:serviceaccount:payments:billing-worker -n payments
```

Run these checks after changing bindings, and add them to deployment pipelines for
sensitive namespaces.

## Image pull secrets on the account

A ServiceAccount can carry `imagePullSecrets`. The admission controller copies
them into Pods that do not list their own, so registry credentials can be managed
in one place:

```shell
kubectl patch serviceaccount billing-worker -n payments \
  -p '{"imagePullSecrets": [{"name": "registry-cred"}]}'
```

This avoids repeating the secret in every Pod template of the application.

## Finding Pods that rely on the default

List Pods and the account each one runs as:

```shell
kubectl get pods -n payments \
  -o custom-columns=NAME:.metadata.name,SA:.spec.serviceAccountName
```

Rows showing the default account mark workloads that should receive their own
identity.

## Cleaning up unused accounts

ServiceAccounts that no Pod references still hold valid legacy tokens if any were
created as Secrets. Periodically list accounts and remove the ones that are not in
use:

```shell
kubectl get serviceaccounts --all-namespaces
kubectl delete serviceaccount old-batch -n payments
```

Deleting an account invalidates its tokens, so confirm with the owning team first.

## Troubleshooting

* A Pod rejected at creation with a message about a missing ServiceAccount means
  the account named in the spec does not exist in that namespace.
* `Forbidden` responses naming `system:serviceaccount:<namespace>:<name>` show
  which identity lacks a permission.
* If token files are missing, check `automountServiceAccountToken` on both the
  Pod and the account.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
