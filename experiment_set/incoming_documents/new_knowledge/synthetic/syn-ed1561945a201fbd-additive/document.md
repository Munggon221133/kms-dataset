---
title: Hardening Service Account Token Usage
content_type: concept
weight: 55
---

<!-- overview -->
Every Pod runs with a service account, and by default the credentials of that
account are mounted into each container. This page describes practices that reduce
the risk of those credentials being misused, with a focus on deciding which
workloads should receive a token at all.

It assumes that you are familiar with [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/).

<!-- body -->
## Decide who needs a token

Most application containers never call the Kubernetes API. For those workloads, a
mounted token is only a liability, because anyone who can run a command in the
container can read it and use the permissions of the service account.

Group your workloads into two classes:

* **API clients**, such as controllers and operators, which need a token.
* **Everything else**, such as web servers and batch jobs, which do not.

You can turn off token mounting for a whole service account, or for a single Pod.
The `automountServiceAccountToken` field exists on both the ServiceAccount and the
Pod spec, and the Pod spec takes precedence when both are set.

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: web-frontend
automountServiceAccountToken: false
```

A Pod that needs a token anyway can opt back in while it uses the same service
account:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: metrics-sidecar-demo
spec:
  serviceAccountName: web-frontend
  automountServiceAccountToken: true
  containers:
  - name: app
    image: registry.example/app:1.0
```

## Create one service account per workload

Do not let unrelated workloads share the `default` service account of a namespace.
When many workloads share one account, granting a permission to one of them grants
it to all of them.

A workable pattern is:

1. Create a dedicated ServiceAccount for each workload that talks to the API.
2. Create a Role that lists only the verbs and resources the workload uses.
3. Bind the Role to the ServiceAccount with a RoleBinding in the same namespace.
4. Reference the ServiceAccount from the Pod template with `serviceAccountName`.

Prefer namespaced Roles to ClusterRoles when the workload only needs access to its
own namespace.

## Audit which Pods carry a token

To find Pods that have the default mounting behavior and run as the default
service account, list the service account name for each Pod:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,POD:.metadata.name,SA:.spec.serviceAccountName
```

Review the output for Pods that use the `default` account and consider whether they
need a token. You can also confirm from inside a container whether a token is
mounted:

```shell
kubectl exec <pod-name> -- ls /var/run/secrets/kubernetes.io/serviceaccount
```

If token mounting is turned off, the directory does not exist.

## Check what an account is allowed to do

Use `kubectl auth can-i` with impersonation to see the effective permissions of a
service account before you rely on it:

```shell
kubectl auth can-i --list \
  --as=system:serviceaccount:my-namespace:web-frontend \
  --namespace=my-namespace
```

Any permission in this list is available to every container that mounts the token.
Remove rules that the workload does not use.

## Limit the lifetime of tokens

Where the projected volume mechanism is available, request a token with a limited
lifetime and a specific audience instead of using a long-lived token Secret:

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

* Turning off token mounting does not remove the service account's permissions.
  It only stops the credentials from being placed in the container.
* A Pod that is already running keeps the mounted token. Changing a
  ServiceAccount only affects Pods that are created afterward.
* Some add-ons expect a token to be present. Test an add-on in a staging cluster
  before you disable token mounting for its namespace.

## {{% heading "whatsnext" %}}

* Read about [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Learn how to [configure service accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/).
* See [RBAC authorization](/docs/reference/access-authn-authz/rbac/).
