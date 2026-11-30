---
title: Verify TLS and Reachability of a Webhook Endpoint
content_type: task
weight: 70
---

<!-- overview -->

Webhook-based extensions such as CRD conversion webhooks and admission webhooks
are called by `kube-apiserver` over HTTPS. When a webhook is configured with a `url`,
a handful of small mistakes account for most failed calls: a certificate that does
not match the name in the URL, a missing CA bundle, or a port that the apiserver
cannot reach. This page shows how to check each of these before you register the
webhook with the cluster.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You also need `openssl` and `curl` on a machine that has the same network view as
your control plane nodes, and a webhook server you can already start.

<!-- steps -->

## Decide how the webhook is addressed

A `url` has the form `scheme://host:port/path`. The `host` should not refer to a service running in the cluster; use
a service reference by specifying the `service` field instead.

Whichever form you pick, the name or address that the apiserver connects to is the
name that the serving certificate has to cover. Keep a note of it, because the
checks below use it.

## Inspect the serving certificate

Print the subject alternative names (SANs) of the certificate your webhook serves:

```shell
openssl x509 -in webhook-server.crt -noout -ext subjectAltName
```

The output lists every DNS name and IP address the certificate is valid for:

```
X509v3 Subject Alternative Name:
    DNS:webhook.example.com, IP Address:10.0.0.12
```

The name used in the webhook configuration must appear in this list. Go's TLS
verification, which the apiserver uses, ignores the common name (CN) field, so a
certificate that only sets a CN will be rejected even when it looks correct.

## Confirm the certificate chains to your CA bundle

The `caBundle` field holds a PEM-encoded CA certificate, base64 encoded when it is
written into a manifest. Verify that the serving certificate is signed by the same
CA you intend to publish:

```shell
openssl verify -CAfile ca.crt webhook-server.crt
```

A result of `webhook-server.crt: OK` means the chain is valid. Then produce the value
for the manifest:

```shell
base64 -w0 ca.crt
```

If you keep the CA in a file next to the manifest, regenerate the encoded value
whenever the CA is rotated. A stale `caBundle` is a common reason for a webhook
that worked for months and then began to fail.

## Test the endpoint with curl

Run the request from a control plane node, or from a machine on the same network,
because that is where the apiserver makes the call:

```shell
curl --cacert ca.crt https://webhook.example.com:8443/convert \
  -H 'Content-Type: application/json' \
  -d '{"apiVersion":"apiextensions.k8s.io/v1","kind":"ConversionReview","request":{}}'
```

Interpret the result as follows:

- A TLS error such as `certificate is valid for ... not ...` means the SAN list does
  not cover the name in the URL.
- A connection timeout points to a firewall rule or a route problem between the
  control plane and the webhook server.
- An HTTP error from the application means the network path and TLS are fine, and
  you should look at the webhook's own logs.

An empty `request` is not a valid review, so expect the application to reject it with
an error of its own. What matters at this stage is that the error comes from your
server and not from the network or TLS layer.

## Set a sensible timeout

Calls to a webhook block the API request that triggered them. Keep the server fast
and set `timeoutSeconds` in the webhook configuration where the API supports it, so a
slow server cannot hold up unrelated requests. A value of a few seconds is a
reasonable starting point; raise it only if the work the webhook does demands it.

## Read the apiserver logs

When a call fails, the apiserver logs the reason. On a control plane node that runs
the apiserver as a static pod, look at the container log:

```shell
kubectl logs -n kube-system kube-apiserver-<node-name> | grep -i webhook
```

Messages that mention `x509`, `connection refused` or `context deadline exceeded`
map directly onto the three failure classes described above.

## Keep the checks in a script

Because the checks are cheap, put the SAN listing, the `openssl verify` command and
the `curl` call in one script and run it whenever you rotate certificates or move
the webhook to a different machine. Running it in CI against a staging cluster
catches problems before they reach production.

## {{% heading "whatsnext" %}}

* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
* Read about
  [versions in CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/).
