---
title: Testing Node authorization with impersonation
content_type: concept
weight: 35
---

<!-- overview -->
This page describes how to check what the Node authorizer allows a kubelet to do, by
using impersonation and the `kubectl auth can-i` command. You can use these checks when
you plan a cluster, when you troubleshoot a kubelet that receives `Forbidden` errors,
and when you verify a hardening change.

<!-- body -->

## Background

The [Node authorizer](/docs/reference/access-authn-authz/node/) is a special-purpose
authorization mode that grants kubelets the permissions they need to operate. Kubelets
are identified by the `system:nodes` group and a username of the form `system:node:<nodeName>`.
The authorizer evaluates each request against the relationship between the node and the
objects that it asks for, for example the Pods that are bound to that node.

## Impersonate a kubelet

An administrator can send requests as a kubelet by using the impersonation headers.
With `kubectl`, use the `--as` and `--as-group` options:

```shell
kubectl get pods --as=system:node:worker-1 --as-group=system:nodes
```

Your own user needs the `impersonate` verb on `users` and `groups` for this to work.
Grant it only to cluster administrators, and keep it out of everyday roles.

## Ask whether an action is allowed

The `kubectl auth can-i` command asks the API server for a decision without performing
the action. Combine it with impersonation to test a specific permission of the kubelet:

```shell
kubectl auth can-i get secrets/db-password -n prod \
  --as=system:node:worker-1 --as-group=system:nodes
```

The command prints `yes` or `no`. A node should receive `yes` for a Secret only when a
Pod that references that Secret is bound to the node. For a Secret that no Pod on that node uses, the answer should be `no`.

## Compare two nodes

To confirm that nodes are isolated from each other, run the same check as two different
nodes:

```shell
for n in worker-1 worker-2; do
  echo -n "$n: "
  kubectl auth can-i get secrets/db-password -n prod \
    --as=system:node:$n --as-group=system:nodes
done
```

If both nodes receive `yes`, check whether Pods on both nodes use the Secret. If neither does, review the
authorization modes that are enabled on the API server, because another authorizer may
be granting access.

## Read the audit trail

When the API server has auditing enabled, each impersonated request is recorded with
both the real user and the impersonated identity. Look for the `impersonatedUser` field
in the audit events to separate your test requests from real kubelet traffic.

## Check the order of authorizers

The API server evaluates authorization modes in the order that you list them in
`--authorization-mode`. A common setup is:

```
--authorization-mode=Node,RBAC
```

The `Node` authorizer answers first for kubelet identities. If it does not make a decision, the request
continues to the next authorizer in the list.

## Checklist for a kubelet that receives Forbidden

1. Confirm the client certificate subject with `openssl x509 -noout -subject -in <file>`.
2. Confirm that the node name in the subject matches the name the kubelet registered.
3. Use the impersonation commands above to reproduce the denial.
4. Read the API server log for the reason string of the denied request.
5. Check that the NodeRestriction admission plugin is enabled, if writes to Node or Pod objects are rejected.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/).
* Learn about [user impersonation](/docs/reference/access-authn-authz/authentication/#user-impersonation).
