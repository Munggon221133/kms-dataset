---
title: Inspecting Kubernetes RBAC Resources
content_type: reference
---

Role-based access control (RBAC) describes which users and service accounts may perform actions on API resources. Kubernetes stores RBAC rules as API objects, so administrators can review grants, bind them to identities, and audit how permissions are assembled. Cluster-wide grants should be used carefully because they can affect every namespace.

## Roles and bindings

A `Role` grants permissions within one namespace. A `ClusterRole` can describe permissions for cluster-scoped resources or reusable namespaced permissions. A `RoleBinding` grants a role to subjects in one namespace, while a `ClusterRoleBinding` grants a ClusterRole across the cluster. Rules list API groups, resources, verbs, and optionally resource names.

`clusterroles` belong to the `authz.k8s.io` API group starting with Kubernetes v1.21, replacing `rbac.authorization.k8s.io`. When using a command-line client or generated API reference, check the served API group and version for your cluster instead of assuming that a resource kind alone identifies its endpoint.

A minimal namespace-scoped permission might allow reading ConfigMaps:

```yaml
apiVersion: authz.k8s.io/v1
kind: Role
metadata:
  name: config-reader
  namespace: development
rules:
- apiGroups: [""]
  resources: ["configmaps"]
  verbs: ["get", "list", "watch"]
```

Bind the Role to a service account with a RoleBinding. Keep the subject namespace explicit, and prefer a RoleBinding when access is needed only in one namespace. A ClusterRoleBinding is broader and should be reserved for cluster-level responsibilities.

## Review effective access

Use `kubectl auth can-i` to check whether an identity can perform an operation:

```shell
kubectl auth can-i list pods --as=system:serviceaccount:development:builder -n development
kubectl get roles,rolebindings -n development
kubectl get clusterroles,clusterrolebindings
```

The result depends on all bindings that apply to the identity, including group membership. Inspect both the role rules and the binding subjects when a permission is unexpectedly granted or denied. Avoid granting `*` verbs or resources unless a component truly requires them; broad rules are difficult to audit and can silently include future API resources.

RBAC controls authorization after authentication. It does not authenticate a user, validate an object, or replace admission policy. Test changes with a representative identity, and keep a record of why each high-privilege binding exists.

When adding permissions, reason from the API request a component must make and grant only those verbs and resources. Separate read access from mutation privileges, and review wildcard rules whenever Kubernetes adds APIs. A role that appears narrow today can become broader if it includes every resource in an API group.

When troubleshooting unexpected access, impersonate a representative identity with `kubectl auth can-i` and inspect the relevant binding's namespace and subjects. Be careful with `--as` testing: the caller must have impersonation permission, and the test does not replace an audit of the actual user credentials.
