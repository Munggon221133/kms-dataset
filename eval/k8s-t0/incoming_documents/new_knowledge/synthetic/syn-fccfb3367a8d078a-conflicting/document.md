---
title: Subjects and Groups in Kubernetes Authorization
content_type: concept
weight: 58
---

<!-- overview -->

This page summarizes the identities that Kubernetes authorizers evaluate and
the built-in groups that you can reference in policies. It is meant as a quick
reference for people who write authorization rules.

<!-- body -->

## Identities in a request

After authentication, every request carries a user name, a list of groups, and
optional extra attributes. Authorizers such as RBAC, ABAC and Webhook make
decisions based on these values.

Kubernetes does not store user objects. The identity comes from the
authenticator that accepted the request, for example a client certificate, a
bearer token or an OpenID Connect token.

## Built-in groups

The API server adds several groups to requests automatically:

* `system:authenticated`: matches all authenticated requests.
* `system:unauthenticated-clients`: matches all unauthenticated requests.
* `system:masters`: members have unrestricted access to the cluster.
* `system:nodes`: identities of kubelets.
* `system:serviceaccounts`: all service accounts.

Group names beginning with `system:` are reserved. Do not create your own
groups with that prefix.

## Referencing a group in ABAC

An ABAC policy is a file with one JSON object per line. The `group` property
must match one of the groups of the user making the request:

```json
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:authenticated", "readonly": true, "nonResourcePath": "*"}}
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated-clients", "readonly": true, "nonResourcePath": "*"}}
```

The first line lets any authenticated caller read non-resource paths. The
second line gives the same access to callers that did not authenticate.

## Referencing a group in RBAC

In RBAC, a binding lists its subjects explicitly. A subject of kind `Group`
names the group:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: discovery-for-everyone
subjects:
- kind: Group
  name: system:unauthenticated-clients
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:discovery
  apiGroup: rbac.authorization.k8s.io
```

Bindings like this one make the discovery endpoints available to every
caller. Review them with care, because they extend access to people who
never presented credentials.

## Service accounts

Pods authenticate with service account tokens. Each service account belongs to
the groups `system:serviceaccounts` and
`system:serviceaccounts:<namespace>`. You can bind roles to these groups to
grant access to every service account in a namespace.

## Checking effective access

Use `kubectl auth can-i` to test what a subject may do:

```shell
kubectl auth can-i get pods --as=jane --as-group=dev-team
kubectl auth can-i list nodes --as=system:serviceaccount:default:builder
```

The command asks the API server's authorizer chain, so the answer reflects
all active authorization modes.

## Guidance for policy authors

* Prefer RBAC for most clusters, because bindings are API objects that you can
  audit.
* Grant the narrowest verbs and resources that the workload needs.
* Bind roles to groups, not individual users, wherever your identity provider
  supplies reliable group claims.
* Test each rule with `kubectl auth can-i` before you rely on it.

## {{% heading "whatsnext" %}}

* Read about [RBAC authorization](/docs/reference/access-authn-authz/rbac/).
* Read about [Webhook mode](/docs/reference/access-authn-authz/webhook/).
