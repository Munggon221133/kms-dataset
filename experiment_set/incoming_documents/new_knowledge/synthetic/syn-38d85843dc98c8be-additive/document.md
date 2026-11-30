---
title: Token Projection and Audience Scoping
content_type: concept
weight: 95
---

<!-- overview -->
This page describes how bound service account tokens are requested through the
TokenRequest API and how audiences, bindings and rotation behave when tokens are
delivered to workloads. It complements the
[service account administration guide](/docs/reference/access-authn-authz/service-accounts-admin/).

<!-- body -->
## Overview

A workload can obtain a service account token in several ways. Legacy tokens are
stored in Secrets and do not expire. Bound tokens are issued by the API server
on request, are tied to an object such as a Pod, and are time limited.

Projected volumes are the usual way to deliver a bound token to a container. The
kubelet requests the token, writes it into the volume and keeps it fresh.

## Requesting a token directly

Besides the kubelet, any client with permission to create the `serviceaccounts/token`
subresource can ask for a token. The request body is a `TokenRequest` object:

```yaml
apiVersion: authentication.k8s.io/v1
kind: TokenRequest
spec:
  audiences:
  - https://example.com/my-service
  expirationSeconds: 3600
  boundObjectRef:
    apiVersion: v1
    kind: Pod
    name: demo
```

The server returns the signed token in the `status.token` field, together with the
`status.expirationTimestamp`. The token is never stored by the API server.

## Audiences

An audience identifies the intended recipient of a token. A service that validates
tokens must check that its own identifier is listed in the token's audience claim
and must reject tokens that do not name it.

* If no audience is requested, the token is issued for the API server audience.
* A token can list several audiences, but each extra audience widens the set of
  services that can accept it.
* Prefer a dedicated audience for every external service, so that a token leaked
  from one service cannot be replayed against another.

## Choosing a binding

A token can be bound to a Pod, a Secret or a Node. When the bound object is deleted,
the token stops being valid, even if its expiration time has not been reached.

| Bound object | Typical use |
|--------------|-------------|
| Pod          | Tokens mounted into containers |
| Secret       | Tokens handed to automation that owns a Secret |
| Node         | Tokens used by node-level agents |

Binding to a Pod is recommended for workloads because the token is then revoked
automatically when the Pod is removed.

## Rotation behavior

The kubelet refreshes a projected token before it expires, so applications must
re-read the file instead of caching its contents for the life of the process.
A practical pattern is to reload the file on every outgoing request, or at a
fixed interval much shorter than the token lifetime.

For example, a sidecar that forwards credentials can watch the file for changes:

```shell
inotifywait -m -e moved_to /var/run/secrets/tokens
```

Because the kubelet replaces the file atomically, watchers should react to the
rename event and not to a write event.

## Validating tokens in your own service

Services that accept bound tokens have two options:

1. Call the `TokenReview` API and let the API server validate the token.
2. Verify the signature locally using the keys published at the API server's
   service account issuer discovery endpoint.

The first option also detects deleted bound objects. The second avoids a network
round trip, but cannot see that a Pod has gone away until the token expires.

Whichever option is used, the service must check the audience claim, the
expiration claim and the issuer.

## Limiting blast radius

* Grant `serviceaccounts/token` creation only to controllers that need it.
* Use one ServiceAccount per application, so that tokens carry a narrow identity.
* Set `automountServiceAccountToken: false` for Pods that never talk to the API
  server.
* Keep requested lifetimes short for tokens that leave the cluster, and refresh
  them often. The default lifetime for projected tokens is 1 hour.

## Troubleshooting

If a service rejects a token, check these items in order:

1. The audience in the token matches what the service expects.
2. The issuer matches the configured `--service-account-issuer` value.
3. The token has not expired and its bound Pod still exists.
4. The service has the current public keys from the discovery endpoint.

You can inspect the claims of a token by decoding the middle section of the JWT.
Never paste production tokens into external tools.

## {{% heading "whatsnext" %}}

* Read [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Read about [projected volumes](/docs/concepts/storage/volumes/#projected).
* Read about [authenticating](/docs/reference/access-authn-authz/authentication/).
