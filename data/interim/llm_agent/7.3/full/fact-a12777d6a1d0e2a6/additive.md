---
title: Inspecting RBAC Objects with kubectl
content_type: concept
weight: 25
---

<!-- overview -->
`kubectl` includes several subcommands that help you inspect and test role-based access
control (RBAC) objects. This page collects usage patterns for listing, describing and
checking roles, and for finding out what a given subject is allowed to do.

<!-- body -->

## Listing RBAC objects

RBAC objects are ordinary API resources, so the usual `kubectl get` commands apply.
`ClusterRole` and `ClusterRoleBinding` objects are cluster-scoped, while `Role` and
`RoleBinding` objects live in a namespace.

```shell
kubectl get clusterroles
kubectl get clusterrolebindings
kubectl get roles,rolebindings --namespace=default
```

To see all four kinds across every namespace, add `--all-namespaces`:

```shell
kubectl get roles,rolebindings --all-namespaces
```

## Finding the API group of a resource

To find out which API group a resource belongs to, use `kubectl api-resources`.
It prints the group in the `APIGROUP` column. You can filter by group with `--api-group`:

```shell
kubectl api-resources --api-group=rbac.authorization.k8s.io
```

The `-o wide` option adds the list of supported verbs for each resource, which is
useful when you write a rule for a role.

```shell
kubectl api-resources --api-group=rbac.authorization.k8s.io -o wide
```

## Describing a role

`kubectl describe` prints the rules of a role in a table, one row per rule:

```shell
kubectl describe clusterrole view
```

The columns show the resources, the non-resource URLs, the resource names and the verbs
of each rule. This is easier to read than the full YAML when you want a quick summary.

To see the complete object, use `-o yaml`:

```shell
kubectl get clusterrole view -o yaml
```

## Checking permissions with auth can-i

The `kubectl auth can-i` subcommand asks the API server whether an action is allowed.
Use it to check your own access:

```shell
kubectl auth can-i create deployments --namespace=dev
```

An administrator can check the access of another user or service account with `--as`:

```shell
kubectl auth can-i list secrets --namespace=dev --as=jane-doe
kubectl auth can-i get pods --as=system:serviceaccount:dev:build-bot
```

The command prints `yes` or `no`. The exit status is zero for `yes` and non-zero for `no`,
which makes the command usable in scripts.

### Listing everything you can do

Use the `--list` option to print all the actions that are allowed in a namespace:

```shell
kubectl auth can-i --list --namespace=dev
```

## Creating roles from the command line

For quick experiments, `kubectl` can create roles and bindings without a manifest:

```shell
kubectl create role pod-reader --verb=get,list,watch --resource=pods
kubectl create rolebinding read-pods --role=pod-reader --user=jane-doe
```

Add `--dry-run=client -o yaml` to print the generated manifest without creating anything.
This is a convenient way to produce a starting point that you then keep in version control.

```shell
kubectl create clusterrole node-reader --verb=get,list,watch --resource=nodes \
  --dry-run=client -o yaml > node-reader.yaml
```

## Caveats

* `kubectl auth can-i` reflects the decision of the configured authorizers at the time of the
  call. It does not show admission control decisions.
* Roles that use aggregation labels can change when other roles are added, so a described
  role may list rules that were not written into it directly.
* The `--as` option requires permission to impersonate the named user.

## Good practices

* Keep role manifests in version control and apply them with `kubectl apply`.
* Check access with `auth can-i` after creating or editing a role.
* Prefer namespaced roles when the access is limited to a single namespace.

## {{% heading "whatsnext" %}}

* Read [Overview of kubectl](/docs/reference/kubectl/overview/).
* Read [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
