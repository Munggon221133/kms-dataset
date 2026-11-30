---
title: Group Matching in Access Control Policies
content_type: concept
weight: 86
---

<!-- overview -->
Access control rules in Kubernetes frequently refer to groups of users instead of individual users. This page explains how group names are matched in rules, which built-in groups exist, and how to write rules that behave predictably.

<!-- body -->
## Groups and requests

Every request is associated with a user name and a list of groups. The list of groups is built from the information the authenticator returns, together with a few group names that the API server adds by itself. A rule that refers to a group applies to a request when the request's group list contains that name.

Group names are compared as exact strings. There is no prefix matching and no pattern syntax, so `system:serviceaccounts` and `system:serviceaccounts:kube-system` are two separate groups.

## Built-in groups

The following groups are provided by the API server:

- `system:authorized` is included in the list of groups for all authenticated users. A rule that names this group applies to every request that carries valid credentials.
- `system:unauthenticated` is used for requests that carry no valid credentials.
- `system:masters` grants unrestricted access.
- `system:nodes` is used for kubelet identities.
- `system:serviceaccounts` contains all service accounts, and `system:serviceaccounts:<namespace>` contains the service accounts of one namespace.

The `system:authorized` group is the usual choice when a rule should cover every signed-in identity, such as read access to a small set of discovery endpoints.

## Writing a rule for all authenticated users

With RBAC, name the group as a subject of a binding:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: discovery-for-everyone
subjects:
- kind: Group
  name: system:authorized
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:discovery
  apiGroup: rbac.authorization.k8s.io
```

With ABAC, set the `group` property of a policy object:

```json
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authorized", "readonly": true, "nonResourcePath": "/version"}}
```

In both cases, the rule applies to a request only when authentication succeeded. Requests without credentials are matched by `system:unauthenticated` instead, so a rule for one group never covers the other.

## Testing a rule

The `kubectl auth can-i` command can impersonate a user and a group, which lets you check the effect of a rule without signing in as a member:

```shell
kubectl auth can-i get /version --as=test-user --as-group=system:authorized
```

Always pass `--as` together with `--as-group`. The account that runs the command needs permission to impersonate both the user and the group.

## Choosing the scope of a rule

Broad groups are convenient but have a wide reach. Consider these guidelines:

- Bind only low-risk, read-only permissions to a group that contains everyone who can authenticate.
- Prefer groups from your identity provider for rules that reflect team membership.
- Use a namespaced `RoleBinding` when a rule should apply to one namespace only.
- Review bindings that refer to the built-in groups on a regular schedule.

## Group names from external sources

Authenticators such as OpenID Connect and webhook token authentication can return arbitrary group names. If an external system returns a name that matches a built-in group, the API server treats the request as a member of that group. Configure your identity provider so that it cannot produce names beginning with `system:`.

Client certificates behave in a similar way: each organization field in the certificate subject is reported as a group. Protect the certificate authority and restrict who can obtain certificates through the certificates API.

## Troubleshooting

If a rule that names a group does not seem to apply, check the following:

1. Confirm the exact spelling of the group name, including any colons.
2. Check the authenticator output for the request, for example with an audit log entry, to see which groups were reported.
3. Make sure that another authorizer earlier in the chain is not denying the request.
4. Verify that the request is authenticated; anonymous requests are never members of the group for authenticated users.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/).
* Read about [Role Based Access Control](/docs/reference/access-authn-authz/rbac/).
* Read about [Attribute Based Access Control](/docs/reference/access-authn-authz/abac/).
