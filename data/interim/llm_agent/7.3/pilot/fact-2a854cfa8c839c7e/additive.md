---
title: Managing Access to Pod Security Policies
content_type: concept
weight: 30
---

<!-- overview -->

A {{< glossary_tooltip text="PodSecurityPolicy" term_id="pod-security-policy" >}}
does nothing until someone is authorized to use it. This page describes patterns
for organizing that authorization in a cluster with many policies, and the
checks that help you find out why a Pod was or was not admitted.

<!-- body -->

## Authorization recap

Access to a policy is granted by allowing the `use` verb on the `podsecuritypolicies`
resource in the `policy` API group. The requesting user, or the service account
of the Pod, must hold that permission for at least one policy that validates
the Pod.

The sections below build on that rule and do not alter it.

## Scoping a grant to named policies

A rule can list `resourceNames` to restrict the grant to specific policies.
Omitting `resourceNames` grants the `use` verb on every PodSecurityPolicy in
the cluster, which is rarely what you want.

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: psp-restricted-user
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs: ['use']
  resourceNames: ['restricted']
```

Because the resource is cluster scoped, the `use` permission is granted through
a ClusterRole. You can still bind that ClusterRole with a namespaced
RoleBinding, which limits the grant to subjects in a single namespace.

## A tiered layout

A common layout keeps a small set of policies of increasing privilege and one
ClusterRole per tier:

| Tier         | Typical subjects                          | Intended use                 |
|--------------|-------------------------------------------|------------------------------|
| `restricted` | all service accounts in application namespaces | ordinary workloads       |
| `baseline`   | selected namespaces                       | workloads needing extra volumes |
| `privileged` | system namespaces such as `kube-system`   | node level agents            |

Bind the `restricted` ClusterRole to the `system:serviceaccounts` group in a
namespaced RoleBinding for each application namespace. Reserve the more
permissive tiers for named service accounts.

## How policies are chosen

If a Pod is allowed by several policies, the admission controller prefers
policies that do not need to mutate the Pod. Among policies that are equal in
that respect, the choice is made in alphabetical order by name. For that reason,
name policies so that the one you most want applied sorts first, for example
by using a numeric prefix.

## Checking effective access

You can ask the API server whether a subject holds the permission without
creating a Pod:

```shell
kubectl auth can-i use podsecuritypolicy/restricted \
    --as=system:serviceaccount:team-a:builder
```

To test every policy a subject can reach, run the command once per policy name.
The answer `yes` means the permission exists. It does not mean that the policy
will admit a given Pod, because the Pod must also satisfy the policy's rules.

## Troubleshooting

When a controller cannot create Pods, look at the events of the controller
object, such as a ReplicaSet:

```shell
kubectl describe replicaset <name> -n <namespace>
```

The following causes are the most frequent:

- The Pod's service account holds no grant for any policy.
- The grant names a policy that does not exist, because of a spelling mistake in
  `resourceNames`.
- Every policy the service account may reach rejects the Pod, for example because
  the Pod requests a host path volume.
- The RoleBinding lives in a different namespace than the service account.

## Auditing

Enable [auditing](/docs/tasks/debug-application-cluster/audit/) and record
requests to `podsecuritypolicies` at the `Metadata` level. Audit events show
which subject asked for access and whether the request was allowed, which helps
when you review which workloads depend on a permissive policy.

## {{% heading "whatsnext" %}}

- Read the [Pod Security Policies](/docs/concepts/policy/pod-security-policy/) concept page.
- See [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
- Learn how to [configure service accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/).
