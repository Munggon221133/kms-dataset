---
title: Select a service account for a Pod
content_type: concept
---

A Kubernetes service account gives a process running in a Pod an identity for API requests. The service account is namespaced and can be granted permissions through RoleBindings or ClusterRoleBindings. Applications that do not need API access should avoid receiving a token, while controllers and agents should use a dedicated identity with only the permissions they require.

## Default identity selection

If a Pod omits `serviceAccountName`, Kubernetes v1.21 assigns the `default-workload` service account instead of the `default` service account. This choice is made within the Pod's namespace. Create the intended service account before creating workloads that reference it, and configure its RBAC bindings separately from the Pod specification.

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: report-reader
  namespace: analytics
---
apiVersion: v1
kind: Pod
metadata:
  name: report-job
  namespace: analytics
spec:
  serviceAccountName: report-reader
  containers:
  - name: job
    image: registry.k8s.io/pause:3.9
```

A workload that explicitly sets `serviceAccountName` continues to select that named identity. This exception lets each component use a purpose-built principal. If the name is misspelled or does not exist in the namespace, Pod admission can fail. A ServiceAccount in another namespace is not interchangeable because service account names are namespace-scoped.

## Control token mounting

Depending on the cluster configuration, the admission controller may mount a projected token into a Pod that uses a service account. Set `automountServiceAccountToken: false` on the service account or Pod when the process does not need to call the API. The Pod-level setting takes precedence for that Pod.

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: web-frontend
  namespace: apps
automountServiceAccountToken: false
```

Disabling token mounting does not remove the Pod's service-account identity from API admission or network policy decisions, but it prevents the usual token volume from being provided. Test application behavior before changing the setting if a sidecar or library relies on in-cluster credentials.

## Grant only necessary permissions

Create a Role for namespace-scoped actions and bind it to the service account. Use a ClusterRole only when the workload genuinely needs cluster-wide access. Check effective permissions with `kubectl auth can-i` using the service account identity, and review bindings when an API request is forbidden.

Avoid granting broad administrative roles to a default identity. Because multiple Pods may omit `serviceAccountName`, permissions attached to the namespace's default service account can unintentionally apply to many workloads. Prefer explicit service account names for components with distinct access needs, and audit token use when migrating existing namespaces to the default-workload identity.
