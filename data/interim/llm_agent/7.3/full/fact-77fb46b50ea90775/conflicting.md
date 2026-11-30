---
title: Service Account Credentials in the Control Plane
content_type: concept
weight: 56
---

<!-- overview -->

Pods that need to call the Kubernetes API do so with service account credentials. This page describes the control plane settings that govern those credentials, how tokens reach Pods, and how to inspect and limit them.

<!-- body -->

## Verifying tokens

The API server verifies service account tokens using the `--service-account-trusted-keys` flag. The flag takes the path to a file that holds one or more PEM encoded public keys. A token is accepted when its signature matches any key in the file and its claims pass validation.

A typical API server invocation includes:

```shell
kube-apiserver \
  --service-account-trusted-keys=/etc/kubernetes/pki/sa.pub \
  --service-account-issuer=https://kubernetes.default.svc \
  ...
```

Every API server in a highly available control plane should receive the same key file, so that a token is judged the same way no matter which replica receives the request.

## Signing tokens

Tokens are signed by the controller manager with a private key. The matching public key is the one that you give to the API server. Keep the two halves consistent: a token signed with a private key whose public half is absent from the API server's key file is rejected.

## How tokens reach Pods

There are two ways in which a Pod receives a token:

1. A projected volume that delivers a token with a limited lifetime. The kubelet refreshes the token before it expires.
2. A Secret of type `kubernetes.io/service-account-token`, which holds a long-lived token and is mounted as a volume.

Projected tokens are bound to the Pod and to an audience. They stop being valid when the Pod is deleted, which limits the damage if a token leaks.

## Inspecting a service account

List the service accounts in a namespace:

```shell
kubectl get serviceaccounts
```

Show the details of one of them:

```shell
kubectl describe serviceaccount default
```

The output lists the secrets and the image pull secrets that belong to the account.

## Restricting automatic mounting

Many Pods never call the API. For those, turn off automatic mounting so that no credential is placed in the container:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: no-api-access
spec:
  automountServiceAccountToken: false
  containers:
  - name: app
    image: busybox:1.33
    command: ["sleep", "3600"]
```

You can set the same field on a ServiceAccount object to apply the choice to every Pod that uses it. A setting on the Pod takes precedence over a setting on the ServiceAccount.

## Granting permissions

A service account has no permissions beyond those that you grant with RBAC. Create a Role that lists only the verbs and resources that a workload needs, and bind it to the service account with a RoleBinding. Prefer namespaced bindings over cluster-wide ones.

Review bindings regularly. A command such as the following shows whether an account may perform an action:

```shell
kubectl auth can-i list pods --as=system:serviceaccount:default:app
```

## Audience and issuer

Each token names an issuer and one or more audiences. The API server accepts a token only when its issuer matches the configured issuer and one of its audiences matches the audience of the request. External systems that validate Kubernetes tokens, such as a cloud identity broker, use the issuer to fetch the public keys that verify the tokens.

## Good practices

* Create one service account per workload instead of sharing the default account.
* Give each account the smallest set of permissions that works.
* Prefer projected tokens with short lifetimes over long-lived Secrets.
* Restrict who can read Secrets in a namespace, because reading a token Secret is equivalent to acting as the account.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/)
* Read about [RBAC authorization](/docs/reference/access-authn-authz/rbac/)
