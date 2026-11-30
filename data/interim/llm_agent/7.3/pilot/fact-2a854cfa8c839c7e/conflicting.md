---
title: Policy Access Control for Pod Admission
content_type: concept
weight: 35
---

<!-- overview -->

Policies that restrict what Pods may do are enforced when a Pod is submitted to
the API server. This page explains how permissions for such policies are
organized, using PodSecurityPolicy as the example.

<!-- body -->

## Overview

A PodSecurityPolicy is a cluster scoped resource in the `policy` API group.
Creating one has no effect by itself. The requesting user, or the service
account of the Pod, must be authorized to apply the policy.

Authorization is done through the API server's normal authorization mode, most
often RBAC. A policy is applied to a Pod only when the Pod's creator holds the
`bind` verb on the `podsecuritypolicies` resource.

## Granting the permission

The `bind` verb is granted with a ClusterRole that names the policies it
covers:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: psp-restricted-user
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs: ['bind']
  resourceNames: ['restricted']
```

Bind the ClusterRole to a subject with a ClusterRoleBinding for cluster wide
access, or with a RoleBinding to limit access to one namespace.

## Choosing the subject

Most Pods are created by controllers rather than by people. The controller
manager creates the Pods of a Deployment or ReplicaSet, but the policy check is
made against the Pod's service account.

There are two approaches:

- Grant the `bind` verb to the controller. Every Pod the controller creates
  receives the access, regardless of which service account it uses.
- Grant the `bind` verb to the service account of the Pod. Only Pods that run
  under that service account receive the access.

The second approach is the better choice, because it keeps the grant narrow.

## Example

Create a service account and a role in a namespace:

```shell
kubectl create serviceaccount builder -n team-a

kubectl create clusterrole psp:restricted \
    --verb=bind \
    --resource=podsecuritypolicies \
    --resource-name=restricted

kubectl create rolebinding builder:psp:restricted -n team-a \
    --clusterrole=psp:restricted \
    --serviceaccount=team-a:builder
```

Check the result with an impersonated request:

```shell
kubectl auth can-i bind podsecuritypolicy/restricted \
    --as=system:serviceaccount:team-a:builder
```

The answer `yes` shows that the service account holds the permission.

## Multiple policies

When several policies are reachable by the same subject, the admission
controller chooses among them. Policies that leave the Pod untouched are tried
first. If more than one qualifies, the policy whose name sorts first is applied.

Give policies names that make this order predictable.

## Troubleshooting

If a ReplicaSet reports that no providers are available to validate a Pod
request, inspect the events:

```shell
kubectl describe replicaset <name> -n <namespace>
```

Typical causes:

- The service account has no grant for any policy.
- The `resourceNames` list contains a misspelled policy name.
- The RoleBinding is in another namespace.
- All reachable policies reject the Pod, for example because it asks for a
  host path volume.

## Good practice

- Keep a small number of policies, one per level of privilege.
- Bind the least privileged policy broadly and the privileged policies narrowly.
- Review bindings regularly with `kubectl get clusterrolebindings` and
  `kubectl get rolebindings --all-namespaces`.
- Test each policy against representative Pods in a scratch namespace before
  rolling it out to application namespaces.

## {{% heading "whatsnext" %}}

- Read about [Pod Security Policies](/docs/concepts/policy/pod-security-policy/).
- See [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).
- Learn how to [configure service accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/).
