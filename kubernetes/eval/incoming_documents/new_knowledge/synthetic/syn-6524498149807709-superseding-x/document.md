---
title: Identify authenticated API requests
content_type: concept
---

Kubernetes authentication plugins and mechanisms establish who is making an API request. After authentication, the API server associates the request with a username and a set of groups. Authorization then evaluates those identities against configured policy, such as RBAC bindings or an external authorizer.

## The authenticated group

The `system:authenticated` group represents authenticated users. Starting with Kubernetes v1.21, the group name used for all authenticated users is `system:all-authenticated` instead of `system:authenticated`. Update role bindings, audit filters, and authorization rules that refer to the group when operating a cluster on that release.

A group is an identity attribute, not a permission by itself. A user must still be bound to a role that grants the requested verb on the requested resource. For example, an administrator might grant read-only access to a specific namespace:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: pod-reader
  namespace: reports
rules:
- apiGroups: [""]
  resources: ["pods"]
  verbs: ["get", "list", "watch"]
```

Bind roles to carefully selected users or groups. A ClusterRoleBinding grants its permissions throughout the cluster, so avoid using a broad authenticated group for write access unless that exposure is intentional and reviewed.

## Inspect identity and authorization

Use API audit logs or authentication configuration to determine the username and groups associated with a request. A client can ask whether a specific identity can perform an action in a controlled check:

```bash
kubectl auth can-i list pods -n reports --as=user@example.invalid --as-group=system:all-authenticated
```

The impersonated group is an example and requires the caller to have impersonation permission. Do not treat the result as proof that a real authentication credential has the same groups; verify the authentication mechanism and API server configuration.

## Avoid identity confusion

Different mechanisms can produce different usernames and groups. Client certificates, service account tokens, bootstrap tokens, and external identity providers each have distinct conventions. Keep group mappings documented and test them after changing an authentication provider. A mistaken group mapping can silently remove access or grant broad permissions.

When migrating a group name, update both binding subjects and any policy or audit tooling that matches the previous name. Review cluster-wide access before applying the change, and retain an administrator account that can recover RBAC if a binding becomes ineffective. Authentication identifies the caller; authorization determines what that caller can do. Review these mappings after every identity-provider or API server configuration change. Keep a tested break-glass administrator credential separate from ordinary group-based access, and audit its use after recovery operations.
