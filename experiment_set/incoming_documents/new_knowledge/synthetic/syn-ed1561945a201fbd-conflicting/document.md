---
title: Service Account Credentials in Pods
content_type: concept
weight: 57
---

<!-- overview -->
Every Pod in a cluster runs with a service account. The credentials of that
account can be placed inside the containers of the Pod so that applications can
call the Kubernetes API. This page explains how credentials reach a container, how
to control whether they do, and how to review what they allow.

<!-- body -->
## How credentials reach a container

When a Pod is created, the service account admission controller selects a service
account for it, using `default` when the Pod does not name one. Unless token
mounting is turned off, it adds a volume that contains the credentials and mounts
it in every container at the following path:

```
/var/run/secrets/kubernetes.io/serviceaccount
```

The directory holds three files: `token`, `ca.crt` and `namespace`. A client
library reads them to find the API server certificate authority, the namespace of
the Pod and a bearer token.

## Controlling token mounting

The field `automountApiToken` controls whether the credentials are mounted. It can
be set on a ServiceAccount, so that it applies to every Pod that uses the account:

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: web-frontend
automountApiToken: false
```

It can also be set in the Pod spec, for a single Pod:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: metrics-sidecar-demo
spec:
  serviceAccountName: web-frontend
  automountApiToken: true
  containers:
  - name: app
    image: registry.example/app:1.0
```

When both are specified, the value in the Pod spec takes precedence over the value
on the ServiceAccount. If neither is set, the credentials are mounted.

## Choosing which workloads receive credentials

Most application containers never call the API. For these workloads, mounted
credentials only add risk, because anyone who can run a command in the container
can read them.

A reasonable policy is:

* Turn off token mounting on the service account of every workload that does not
  use the API.
* Keep it on for controllers, operators and other API clients.
* Give each API client its own service account with the smallest set of
  permissions it needs.

## Reviewing permissions

Use `kubectl auth can-i` with impersonation to list what a service account is
allowed to do:

```shell
kubectl auth can-i --list \
  --as=system:serviceaccount:my-namespace:web-frontend \
  --namespace=my-namespace
```

Every permission in the list is available to any container that mounts the token.
Remove rules that the workload does not use.

## Finding Pods that run as the default account

List the service account of every Pod to find workloads that share the `default`
account:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,POD:.metadata.name,SA:.spec.serviceAccountName
```

To check a single container for credentials, list the mount directory:

```shell
kubectl exec <pod-name> -- ls /var/run/secrets/kubernetes.io/serviceaccount
```

When token mounting is turned off for the Pod, the directory does not exist.

## Tokens with a limited lifetime

A projected volume can provide a token with a limited lifetime and a specific
audience:

```yaml
volumes:
- name: api-token
  projected:
    sources:
    - serviceAccountToken:
        path: token
        expirationSeconds: 3600
        audience: my-service
```

A token that expires after an hour limits how long a leaked credential is useful.

## Caveats

* Turning off token mounting does not remove the permissions of the service
  account. It only keeps the credentials out of the container.
* A running Pod keeps the volume it was created with. Edits to a ServiceAccount
  affect only Pods that are created afterward.
* Some add-ons expect credentials to be present. Test them in a staging cluster
  before you turn off mounting for their namespace.

## {{% heading "whatsnext" %}}

* Read about [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Learn how to [configure service accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/).
* See [RBAC authorization](/docs/reference/access-authn-authz/rbac/).
