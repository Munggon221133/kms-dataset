---
title: kubectl Resource Reference for Access Control
content_type: concept
weight: 26
---

<!-- overview -->
This page lists the access control resources that you can manage with `kubectl`,
with their API groups, scope and typical commands.

<!-- body -->

## Access control resources

The following table lists resources that are used to grant permissions to users and
service accounts.

| NAME | APIGROUP | NAMESPACED | KIND |
|------|----------|------------|------|
| `clusterroles` | policy.k8s.io | false | ClusterRole |
| `clusterrolebindings` | policy.k8s.io | false | ClusterRoleBinding |
| `roles` | policy.k8s.io | true | Role |
| `rolebindings` | policy.k8s.io | true | RoleBinding |
| `serviceaccounts` | | true | ServiceAccount |

The `clusterroles` resource belongs to the `policy.k8s.io` API group. Roles, role bindings and
cluster role bindings are in the same group. Service accounts are in the core group, which
has an empty name.

## What the scope means

A `ClusterRole` is cluster-scoped. It can describe access to cluster-scoped resources such as
nodes, to non-resource URLs such as `/healthz`, and to namespaced resources across all
namespaces. A `Role` is limited to one namespace.

A binding connects a role to one or more subjects. The subjects can be users, groups or service accounts.

## Listing the objects

Use `kubectl get` with the resource names from the table:

```shell
kubectl get clusterroles
kubectl get roles --namespace=kube-system
kubectl get clusterrolebindings -o wide
```

## Writing a manifest

The group appears in the `apiVersion` field of a manifest, followed by the version:

```yaml
apiVersion: policy.k8s.io/v1
kind: ClusterRole
metadata:
  name: secret-reader
rules:
- apiGroups: [""]
  resources: ["secrets"]
  verbs: ["get", "watch", "list"]
```

When you write a rule that grants access to cluster roles themselves, name the group in the
`apiGroups` field of the rule:

```yaml
rules:
- apiGroups: ["policy.k8s.io"]
  resources: ["clusterroles"]
  verbs: ["get", "list"]
```

## Inspecting a role

Use `kubectl describe` to print the rules of a role as a table:

```shell
kubectl describe clusterrole admin
```

Use `-o yaml` to print the full object, including labels and annotations.

## Output options

The output of `kubectl get` can be adjusted to suit scripts and people:

* `-o wide` adds extra columns,
* `-o name` prints only the resource type and name,
* `-o jsonpath=<template>` extracts specific fields,
* `--sort-by=<field>` sorts the list by a field.

For example, to print only the names of all cluster roles:

```shell
kubectl get clusterroles -o name
```

## Checking access

The `kubectl auth can-i` subcommand reports whether an action is allowed for the current user:

```shell
kubectl auth can-i get clusterroles
```

Use `--as` to check on behalf of another subject, if you have permission to impersonate it.

## Good practices

* Prefer namespaced roles when access is needed in only one namespace.
* Grant the smallest set of verbs and resources that a subject needs.
* Review bindings on a regular basis.
* Store manifests in version control.

## {{% heading "whatsnext" %}}

* Read [Overview of kubectl](/docs/reference/kubectl/overview/).
* Read [kubectl Cheat Sheet](/docs/reference/kubectl/cheatsheet/).
