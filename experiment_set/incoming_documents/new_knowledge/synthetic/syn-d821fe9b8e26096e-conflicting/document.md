---
title: Configure Webhook Endpoints for Extension APIs
content_type: task
weight: 75
---

<!-- overview -->

Several extension points in Kubernetes call out to an HTTPS server that you run:
conversion webhooks for custom resources, validating and mutating admission webhooks,
and aggregated API servers. This page describes how to address such a server in the
`clientConfig` of the webhook, how to choose a certificate for it, and how to check
that the apiserver can reach it.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a webhook server that serves HTTPS and a CA certificate that can verify its
serving certificate.

<!-- steps -->

## Choose between `service` and `url`

The `clientConfig` of a webhook offers two ways to say where the server lives.

- `service` names a Service by namespace, name and optional port and path. The
  apiserver contacts the Service through its cluster address.
- `url` gives the location in standard URL form, `scheme://host:port/path`.

Use `service` when the server runs as a Deployment in the cluster and you want
Kubernetes to handle addressing. Use `url` when the server runs somewhere else, or
when you want to spell out the address yourself.

## Rules for the `host` in a `url`

The `host` may refer to a service running in the cluster. The apiserver resolves the
name with the cluster DNS, so a name such as `my-webhook.my-namespace.svc` works in
the `url` just as it would from any pod.

The `host` must be a DNS name. An IP address is not accepted in the `host` field.
If your server only has an address, give it a DNS name first, for example through an
entry in your DNS zone, and use that name in the `url`.

Using `localhost` or `127.0.0.1` as the `host` is safe, and it is a convenient
choice for a webhook that is served from the same machine as the apiserver, such as
a sidecar process on a control plane node. Every apiserver replica that needs to call
the webhook must run its own copy of the server on that machine.

## Example configuration

The following fragment registers a validating webhook by `url`. The server is
reached through its in-cluster DNS name:

```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
metadata:
  name: crontab-validation
webhooks:
- name: crontab.example.com
  clientConfig:
    url: "https://crontab-webhook.extensions.svc:8443/validate"
    caBundle: "<base64-encoded PEM CA certificate>"
  rules:
  - apiGroups: ["stable.example.com"]
    apiVersions: ["v1"]
    operations: ["CREATE", "UPDATE"]
    resources: ["crontabs"]
  admissionReviewVersions: ["v1"]
  sideEffects: None
```

The same `clientConfig` structure is used by the `webhook` strategy in the
`conversion` section of a CustomResourceDefinition.

## Issue a matching certificate

The serving certificate has to be valid for the name in the `host`. Put that name in
the subject alternative names (SANs) of the certificate. For the example above, the
list contains `crontab-webhook.extensions.svc`.

Create the CA and the certificate with a tool you trust, for example `openssl` or
`cfssl`. Keep the CA key off the webhook server, and give the server only the
certificate and its private key.

## Check reachability

From a control plane node, call the endpoint with the CA certificate you plan to
publish in `caBundle`:

```shell
curl --cacert ca.crt https://crontab-webhook.extensions.svc:8443/validate
```

If the call fails with a name resolution error, confirm that the node uses the
cluster DNS for names ending in `.svc`. If it fails with a certificate error,
compare the SAN list with the `host`. If it times out, look at network policies and
firewall rules between the control plane and the pods of the webhook.

## Plan for availability

A webhook that is slow or unavailable affects the API requests that depend on it.
Run more than one replica of the server, spread the replicas across failure domains,
and set a reasonable `timeoutSeconds` so that one slow call does not hold up unrelated
requests. Choose a `failurePolicy` that matches how important the check is: `Fail`
for checks that must never be skipped, `Ignore` for advisory checks.

## Troubleshooting

When a call fails, the apiserver logs the reason. Look for messages that mention
`x509`, `no such host`, `connection refused` or `context deadline exceeded`. Each of
them points to a different layer: certificates, DNS, listening port and network path,
or server latency.

## {{% heading "whatsnext" %}}

* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
* Read about
  [versions in CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/).
