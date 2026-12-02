---
title: Working with Built-in Groups in Authorization
content_type: concept
weight: 85
---

<!-- overview -->
Every request that reaches the Kubernetes API server is associated with a user name and a list of groups. Authorization modes compare these values with their rules. This page describes how to reason about the built-in groups when you write authorization rules, and lists some practical patterns and cautions.

<!-- body -->
## Where groups come from

Group names are supplied by the authentication layer. Depending on how a client authenticates, groups can come from a client certificate (the organization fields of the subject), from a token file, from an OpenID Connect claim, or from an authenticating proxy. The API server does not keep a registry of groups. A group exists only because some authenticator reports it for a request.

In addition to the groups that an authenticator reports, the API server adds a few groups of its own. The `system:authenticated` group is included in the list of groups for all authenticated users, and `system:unauthenticated` is used for anonymous requests. Because these groups are added by the server, you cannot remove them from a user by changing the identity provider.

## Built-in groups at a glance

| Group | Typical use |
|-------|-------------|
| `system:authenticated` | Any request that was successfully authenticated |
| `system:unauthenticated` | Requests with no valid credentials |
| `system:masters` | Full, unrestricted access that bypasses authorization checks |
| `system:nodes` | Kubelet identities, used together with the Node authorizer |
| `system:serviceaccounts` | Every service account in the cluster |
| `system:serviceaccounts:<namespace>` | Every service account in one namespace |

Treat `system:masters` with particular care. Membership grants access that no authorization mode can restrict, so reserve it for break-glass credentials that are stored securely and used rarely.

## Binding rules to a group

With RBAC, you grant permissions to a group by using a `Group` subject in a binding:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: read-nodes-for-everyone
subjects:
- kind: Group
  name: system:authenticated
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: node-reader
  apiGroup: rbac.authorization.k8s.io
```

A binding like this one is convenient, but it applies to every identity that can authenticate to the cluster, including service accounts and, on some clusters, users from external identity providers. Before you create it, confirm that the role grants only what every such identity should be allowed to do.

To grant access to every service account in a single namespace, bind to `system:serviceaccounts:<namespace>` instead of listing accounts one by one.

## Checking the effect of a group rule

You can test what a group is allowed to do without logging in as a member. The `kubectl auth can-i` command accepts `--as` and `--as-group` flags:

```shell
kubectl auth can-i list nodes --as=test-user --as-group=system:authenticated
```

When you specify `--as-group`, also specify `--as`, because impersonating a group without a user name is not allowed. Your own account needs the `impersonate` verb on the matching `users` and `groups` resources for this to work.

For a broader view of existing bindings, list them and filter on the group name:

```shell
kubectl get clusterrolebindings,rolebindings --all-namespaces -o wide | grep system:authenticated
```

## Patterns that work well

- **Prefer narrow groups.** Create groups in your identity provider that reflect real teams, and bind roles to those groups. Reserve the built-in groups for rules that really are meant for everyone.
- **Keep read-only and write access separate.** Use one binding for read access and another for write access, so that you can revoke one without touching the other.
- **Audit bindings that mention broad groups.** Review any binding whose subject is `system:authenticated`, `system:unauthenticated` or `system:serviceaccounts` as part of regular cluster reviews.
- **Prefer namespaced bindings.** A `RoleBinding` that refers to a group limits the effect to a single namespace, even when the group itself is broad.

## Cautions

Group names are plain strings. A user whose certificate lists an organization named like a built-in group is reported as a member of that group, so protect your certificate authority and limit who can request certificates through the API.

Anonymous access, when enabled, is matched by `system:unauthenticated`. If you rely on anonymous requests for health checks, restrict the corresponding rules to the specific non-resource paths that you need.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/) to see how groups are produced.
* Read about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/) for the full binding syntax.
* Read about [Attribute Based Access Control](/docs/reference/access-authn-authz/abac/) for group matching in policy files.
