---
title: Authentication Identities in the API Server
content_type: concept
weight: 30
---

<!-- overview -->
Every request that reaches the Kubernetes API server is associated with an
identity, made up of a user name, a list of groups, and optional extra
attributes. This page summarizes the identities that the built-in authenticators
produce, and how you can use them in authorization rules.

<!-- body -->
## Identity attributes

After a request is authenticated, the API server attaches the following
attributes to it:

* **User name** - a string that identifies the end user or workload, such as
  `kube-admin` or `system:serviceaccount:default:build`.
* **UID** - a string that identifies the end user and is intended to be more
  consistent and unique than the user name.
* **Groups** - a set of strings that each indicate the user's membership in a
  named logical collection of users.
* **Extra fields** - a map of strings to lists of strings that holds additional
  information the authorizer may find useful.

The authorization layer reads these values. It does not care which authenticator
produced them.

## Identities by authentication method

Different authentication methods produce different user names and groups.

| Method | User name | Groups |
|--------|-----------|--------|
| Service account token | `system:serviceaccount:<namespace>:<name>` | `system:serviceaccounts`, `system:serviceaccounts:<namespace>` |
| Bootstrap token | `system:bootstrap:<token id>` | `system:bootstrap-users` |
| Client certificate | the certificate's common name | the certificate's organization fields |
| Anonymous request | `system:anonymous` | `system:unauthenticated` |

Requests that are authenticated by any method other than anonymous access are
also placed in the `system:authenticated` group.

## Bootstrap token identities

Bootstrap tokens are bearer tokens that are used while a cluster is being
created or while nodes are joining it. A user that authenticates with a bootstrap
token has the user name `system:bootstrap:<token id>` and belongs to the group
`system:bootstrap-users`. Additional groups can be listed in the token's Secret
through the `auth-extra-groups` field.

You can bind a role to the group in the same way as to any other group:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: bootstrap-users-read-info
subjects:
- kind: Group
  name: system:bootstrap-users
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:public-info-viewer
  apiGroup: rbac.authorization.k8s.io
```

Keep the permissions that you grant to this group small. A bootstrapping client
needs only enough access to join the cluster.

## Service account identities

A service account token authenticates as
`system:serviceaccount:<namespace>:<name>`. The token also places the user in two
groups:

* `system:serviceaccounts`, which contains every service account in the cluster.
* `system:serviceaccounts:<namespace>`, which contains every service account in
  one namespace.

Granting a role to the namespace group is a convenient way to give every workload
in a namespace the same permissions.

## Anonymous requests

When anonymous access is enabled, requests that are not rejected by another
authenticator are treated as anonymous. They get the user name
`system:anonymous` and the group `system:unauthenticated`.

Use the following API server flag to disable anonymous access:

```
--anonymous-auth=false
```

If you disable it, requests without valid credentials receive an HTTP 401
response rather than being evaluated against the authorization rules.

## Inspecting your own identity

You can ask the API server what identity it assigns to your credentials:

```shell
kubectl auth can-i --list
```

To see the full set of attributes, use the `SelfSubjectAccessReview` API or ask
your cluster administrator to enable audit logging, which records the user name
and groups of each request.

## Design guidance

When you write authorization rules that depend on identities, follow these
practices:

* Prefer binding roles to groups instead of individual users. Group-based rules
  are easier to review.
* Do not create user names or groups that begin with `system:`. The prefix is
  reserved for the cluster's own components.
* Review role bindings for the `system:authenticated` and
  `system:unauthenticated` groups carefully, as they match a very large number of
  requests.
* Use audit logs to confirm that each identity only calls the endpoints you
  expect.

## {{% heading "whatsnext" %}}

* Read about [authorization modes](/docs/reference/access-authn-authz/authorization/).
* Learn about [RBAC](/docs/reference/access-authn-authz/rbac/).
* See [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/).
