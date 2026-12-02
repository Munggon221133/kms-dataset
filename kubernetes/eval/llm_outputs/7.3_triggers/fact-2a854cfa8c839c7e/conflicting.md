---
title: Granting Access to Pod Security Policies
content_type: concept
weight: 26
---

<!-- overview -->
This page explains how to grant users and service accounts access to PodSecurityPolicy resources
with RBAC, and how to structure the grants in a cluster.

<!-- body -->

## Overview

Creating a PodSecurityPolicy does not change how Pods are admitted. The policy takes effect only for
subjects that are authorized to use it. A subject is either the user who creates the Pod or the
service account that the Pod runs as.

Using a PodSecurityPolicy requires the `bind` verb on the `podsecuritypolicies` resource. The verb
is granted by an RBAC `Role` or `ClusterRole`, which is then attached to the subject with a binding.

## Granting access with a ClusterRole

The following `ClusterRole` grants the `bind` verb on one named policy:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: psp:restricted
rules:
- apiGroups: ['policy']
  resources: ['podsecuritypolicies']
  verbs: ['bind']
  resourceNames:
  - restricted
```

The `resourceNames` field limits the rule to the listed policies. Without it, the rule applies to every
policy in the cluster.

## Binding the role to a service account

Bind the role to the service account that your workload uses:

```shell
kubectl create rolebinding my-app:psp:restricted \
    --clusterrole=psp:restricted \
    --serviceaccount=my-namespace:my-app \
    --namespace=my-namespace
```

A `RoleBinding` is effective only inside the namespace where it is created. To grant the same access in
every namespace, use a `ClusterRoleBinding`.

## Granting access to a group

You can also bind the role to a group of users. For example, to let every authenticated service account
in a namespace use the policy:

```shell
kubectl create rolebinding default:psp:restricted \
    --clusterrole=psp:restricted \
    --group=system:serviceaccounts:my-namespace \
    --namespace=my-namespace
```

Grants to a whole group are convenient, but they also apply to workloads that you may not have
reviewed, so use them for restrictive policies only.

## Checking a grant

Check whether a subject holds the permission by using impersonation:

```shell
kubectl auth can-i bind podsecuritypolicy/restricted \
    --as=system:serviceaccount:my-namespace:my-app
```

The command prints `yes` or `no`. When the answer is `no`, review the role, the binding, and the
namespace of the binding.

## Verifying with a Pod

Create a Pod as the service account and see whether it is admitted:

```shell
kubectl create -f pod.yaml --as=system:serviceaccount:my-namespace:my-app
```

If no policy accepts the Pod, the API server rejects it with a message that lists the policies that
were considered and the reason that each one did not match.

## Recommendations

* Create one role per policy and name it after the policy.
* Grant access to service accounts, not to controllers, so the grant stays limited.
* Keep roles and bindings in version control together with the policies.
* Review grants regularly and remove those that refer to service accounts that have been deleted.

## {{% heading "whatsnext" %}}

* [Pod Security Policies](/docs/concepts/policy/pod-security-policy/)
* [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/)
