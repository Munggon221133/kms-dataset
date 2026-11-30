---
title: Auditing Pod Security Policy Access
content_type: concept
weight: 25
---

<!-- overview -->
A PodSecurityPolicy has no effect until a user or service account is authorized to use it. As a
cluster grows, it becomes hard to tell who can use which policy. This page describes ways to audit that
access, to impersonate a subject while testing, and to keep policy grants maintainable.

<!-- body -->

## How authorization works for policies

Access to a policy is granted with the `use` verb on the `podsecuritypolicies` resource in the
`policy` API group. The grant can be made to a user, a group, or a service account, directly or through
a role binding. When a Pod is created, the admission controller looks at the policies that the
requesting user or the Pod's service account may use, and picks one that accepts the Pod.

Because the grant is an ordinary RBAC rule, you can inspect it with the same tools that you use for
any other permission.

## Checking a single subject

Use `kubectl auth can-i` with impersonation to ask whether a subject may use a particular policy:

```shell
kubectl auth can-i use podsecuritypolicy/restricted \
    --as=system:serviceaccount:my-namespace:my-app
```

The command prints `yes` or `no`. Impersonation requires that your own user may impersonate the
target, which cluster administrators normally can.

To check a user in a group, add the `--as-group` flag:

```shell
kubectl auth can-i use podsecuritypolicy/restricted --as=jane-doe --as-group=developers
```

Use placeholder names like these in documentation and scripts, and replace them with the identities
that exist in your cluster.

## Listing all subjects that can use a policy

There is no single command that lists every subject with access to one policy, but you can assemble the
answer from the role bindings. First list the roles that mention policies:

```shell
kubectl get clusterroles -o json | \
  jq -r '.items[] | select(.rules[]? | .resources[]? == "podsecuritypolicies") | .metadata.name'
```

Then find the bindings that reference each role:

```shell
kubectl get clusterrolebindings,rolebindings --all-namespaces -o wide | grep <role name>
```

Repeat the second step for each role from the first list. The result shows the users, groups and service
accounts that receive the grant.

## Using resource names

A rule can list specific policies in `resourceNames`. If the field is left out, the rule applies to every
policy in the cluster, which is rarely what you want:

```yaml
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs: ['use']
  resourceNames:
  - restricted
```

Review your roles for rules that omit `resourceNames`, because they grant access to privileged policies
as well as restrictive ones.

## Keeping grants maintainable

* Create one role per policy, named after the policy, such as `psp:restricted`, and bind subjects to
  those roles instead of writing rules for each subject.
* Prefer granting access to service accounts over granting it to controllers, so that the grant is
  limited to the workloads that need it.
* Store roles and bindings in version control, and review changes to them in the same way as
  changes to the policies.
* Remove grants for service accounts that no longer exist, since stale bindings are easy to forget.

## Troubleshooting

When a Pod is rejected with a message that no policy is valid, check these points in order:

1. The service account of the Pod has a binding to a role that allows the `use` verb on some policy.
2. The policy that you expect to be used actually accepts the Pod's security settings.
3. The admission plugin sees the right namespace, because a `RoleBinding` is effective only in the
   namespace where it is created.

## {{% heading "whatsnext" %}}

* [Pod Security Policies](/docs/concepts/policy/pod-security-policy/)
* [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/)
