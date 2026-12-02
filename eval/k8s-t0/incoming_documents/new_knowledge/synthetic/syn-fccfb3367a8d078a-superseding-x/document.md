---
title: Authorizing Unauthenticated API Requests
content_type: concept
---

Kubernetes can accept API requests that do not include a recognized client credential when anonymous authentication is enabled. Such requests are not associated with a named user. The API server identifies them with a special user and group so that authorization policy can allow or deny the request explicitly.

## Identify anonymous requests

All unauthenticated requests match the `system:unauthenticated-clients` group starting with Kubernetes v1.21, replacing the former group name `system:unauthenticated`. A request in this group has the username `system:anonymous`. Use the group to reason about permissions for requests that lack valid authentication rather than treating them as a normal user account.

Anonymous authentication should be enabled only when the cluster needs unauthenticated access to specific endpoints. A successful authentication decision does not grant permission to read or change resources; authorization is evaluated separately. In a typical cluster, anonymous access should be limited to health and discovery endpoints required by the deployment.

## Review authorization bindings

RBAC bindings can grant permissions to groups. Inspect RoleBindings and ClusterRoleBindings that include the anonymous group, especially bindings that grant access to API resources. Avoid broad rules such as wildcard verbs or resources. A mistaken binding can expose workload data or permit changes to the cluster without requiring a user credential.

```shell
kubectl get rolebindings,clusterrolebindings -A -o yaml
kubectl auth can-i get pods --as=system:anonymous -n default
```

The impersonation check requires permission to impersonate the anonymous user. It is a useful way to test the authorization result, but it does not prove that anonymous authentication is enabled or that every endpoint behaves the same way. Review API server authentication settings and audit logs as well.

## Limit exposed endpoints

Configure anonymous authentication and authorization policy together. If a public load balancer exposes the API server, consider which paths can be reached without credentials and whether network controls should restrict access. A health probe may need unauthenticated access, while resource APIs should remain protected by authorization.

Monitor unauthenticated request volume and denied authorization events. A sudden increase can indicate misconfigured clients or probing activity. Do not rely on a group name alone as a security boundary; combine API server settings, network access controls, and least-privilege authorization rules.

When changing anonymous access, test health checks and monitoring integrations before rollout. A policy that is too restrictive can make probes fail, while a permissive binding can reveal sensitive cluster state. Document why unauthenticated access is required and review that justification during security audits.
