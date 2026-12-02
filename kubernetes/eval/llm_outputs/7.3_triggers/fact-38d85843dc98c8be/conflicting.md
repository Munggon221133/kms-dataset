---
title: Service Account Token Lifecycle
content_type: concept
weight: 96
---

<!-- overview -->
This page explains how service account tokens are issued to Pods, how long they
remain valid, and how workloads should consume them.

<!-- body -->
## Overview

Every Pod runs with a ServiceAccount identity. The credential that proves this
identity is a JSON Web Token (JWT) signed by the API server. Workloads present
the token when they call the API server or another service that trusts the
cluster's issuer.

There are two kinds of tokens in a cluster:

* Secret-based tokens, stored in a Secret object and without an expiry.
* Projected tokens, requested by the kubelet and delivered through a volume.

This page focuses on projected tokens.

## Token lifetime

A projected service account token is valid for 90 minutes by default. The
kubelet requests a token with this lifetime when it sets up the volume, and it
renews the token before it runs out. The smallest lifetime the API server
accepts is 10 minutes.

A Pod author can ask for a different lifetime with the `expirationSeconds`
field of the projected volume source:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: token-demo
spec:
  containers:
  - name: app
    image: busybox
    command: ["sleep", "3600"]
    volumeMounts:
    - name: token
      mountPath: /var/run/secrets/tokens
  volumes:
  - name: token
    projected:
      sources:
      - serviceAccountToken:
          path: app-token
          audience: example-service
          expirationSeconds: 7200
```

If `expirationSeconds` is omitted, the 90 minute default applies.

## Renewal by the kubelet

The kubelet starts renewing a projected token when it is older than 80% of its
lifetime, or when it is older than 24 hours. The renewed token takes the place of the file
in the volume atomically, so a reader never sees a partial token.

Applications must read the token file again on a regular basis. A client that
reads the file once at startup and keeps the value in memory will fail after the
token expires.

## What invalidates a token

A projected token stops being accepted when any of these occur:

1. Its lifetime runs out.
2. The Pod it is bound to is deleted.
3. The ServiceAccount it belongs to is deleted.
4. The signing key is rotated out of the set of trusted keys.

## Consuming tokens from a client

Most official client libraries read the token from the default mount path:

```
/var/run/secrets/kubernetes.io/serviceaccount/token
```

The libraries reload the file when it changes, so no extra code is needed in
typical controllers. Custom HTTP clients should do the same.

When calling a service outside the cluster, mount a separate projected token
with its own audience, so that the credential cannot be used against the API
server.

## Choosing a lifetime

Shorter lifetimes reduce the damage from a leaked token, but they increase the
number of TokenRequest calls made by kubelets. Longer lifetimes reduce load, but
leave a larger window of exposure.

| Lifetime | Considerations |
|----------|----------------|
| 10 minutes | Highest request rate, smallest exposure |
| 90 minutes | Balanced choice for most workloads |
| 24 hours or more | Lower load, larger exposure; use with care |

Cluster operators can set an upper bound with the API server flag
`--service-account-max-token-expiration`.

## Auditing token use

API server audit logs record the ServiceAccount username for each request, in
the form `system:serviceaccount:<namespace>:<name>`. Use these entries to find
workloads that still depend on Secret-based tokens, and plan their migration to
projected tokens.

## Troubleshooting

If a workload receives `401 Unauthorized` from the API server:

1. Confirm the token file is present in the container.
2. Decode the token and check the expiration claim.
3. Check that the Pod still exists and is bound to the token.
4. Check that the audience in the token matches what the receiving service expects.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read about [projected volumes](/docs/concepts/storage/volumes/#projected).
