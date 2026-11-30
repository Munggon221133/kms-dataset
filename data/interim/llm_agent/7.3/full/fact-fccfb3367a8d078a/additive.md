---
title: Auditing Anonymous Access to the API Server
content_type: concept
weight: 60
---

<!-- overview -->

This page explains how to find out whether unauthenticated requests are
accepted by your API server, what they are allowed to do, and how to reduce
their reach. It extends [Authenticating](/docs/reference/access-authn-authz/authentication/)
and [Using ABAC Authorization](/docs/reference/access-authn-authz/abac/).

<!-- body -->

## How anonymous requests are handled

When anonymous requests are enabled and a request is not rejected by another
authenticator, the API server treats it as coming from the user
`system:anonymous` and places it in the group `system:unauthenticated`.
Authorization then decides what the request may do.

Anonymous access is controlled by the `--anonymous-auth` flag of the API
server. The flag is `true` by default for authorization modes other than
`AlwaysAllow`. Some health checks and bootstrap flows depend on it, so
disabling it blindly can break them.

## Test what an anonymous caller can do

Send a request without credentials from a machine that can reach the API
server:

```shell
curl -k https://<api-server>:6443/api
curl -k https://<api-server>:6443/healthz
curl -k https://<api-server>:6443/api/v1/namespaces/default/pods
```

The first two usually succeed because RBAC grants some discovery and health
endpoints to every caller. The last one is expected to return `403 Forbidden`.
An answer with pod data indicates that anonymous callers are over-permitted.

## Ask the authorizer directly

You can check access for the anonymous identity with impersonation if your own
account has permission to impersonate:

```shell
kubectl auth can-i list pods \
  --as=system:anonymous --as-group=system:unauthenticated
```

Run the same check for other verbs and resources that matter to you, such as
`get secrets` and `create pods`.

## Find bindings that include anonymous callers

List role bindings that refer to the unauthenticated group or user:

```shell
kubectl get clusterrolebindings,rolebindings -A -o json | \
  jq -r '.items[] | select(.subjects[]? | .name=="system:unauthenticated"
  or .name=="system:anonymous") | .metadata.name'
```

Review every result. The default discovery bindings are expected. Anything
that grants access to workloads or secrets is not.

## Read the audit log

If you enable auditing, anonymous requests are recorded with the user name
`system:anonymous`. Filter the log for it:

```shell
grep '"username":"system:anonymous"' /var/log/kubernetes/audit.log | head
```

Look for repeated attempts against sensitive paths. A burst of `403` responses
from one source address usually indicates scanning.

## Reduce the exposure

1. Restrict network access to the API server port to trusted networks.
2. Remove bindings that grant more than discovery to anonymous callers.
3. Disable anonymous requests with `--anonymous-auth=false` if your
   cluster components do not need them. Verify the health probes of your load
   balancer first, because they often use anonymous access.
4. Enable audit logging and review it regularly.

## Anonymous access with ABAC

With the ABAC authorization mode, a policy line that sets `group` to
`system:unauthenticated` applies to every anonymous caller. Keep these lines
narrow and read-only:

```json
{"apiVersion": "abac.authorization.kubernetes.io/v1beta1", "kind": "Policy", "spec": {"group": "system:unauthenticated", "readonly": true, "nonResourcePath": "/healthz"}}
```

Restricting the path to a single health endpoint keeps the policy from exposing
resource data.

## {{% heading "whatsnext" %}}

* Read about [RBAC authorization](/docs/reference/access-authn-authz/rbac/).
* Learn how to [configure audit logging](/docs/tasks/debug-application-cluster/audit/).
