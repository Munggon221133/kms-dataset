---
title: Testing and Debugging Webhook Review Responses
content_type: task
weight: 55
---

<!-- overview -->

Webhooks that receive review objects, such as admission webhooks and conversion
webhooks, are ordinary HTTPS services, but they fail in ways that are hard to see from the
outside. This page shows how to capture review requests, replay them against your
service, and verify the response fields before you register the webhook with a cluster.

## {{% heading "prerequisites" %}}

* {{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
* A webhook service that you can reach with `curl` from your workstation.
* A tool such as `jq` for reading JSON.

<!-- steps -->

## Know what a review contains

Every review is a JSON object with an `apiVersion`, a `kind`, and either a `request` or
a `response` stanza. The API server sends the `request` stanza. Your service must
return the same `apiVersion` and `kind`, with the `response` stanza filled in.

The response must contain `uid` copied from the `request.uid` sent to the webhook.
If the `uid` is missing or differs, the API server rejects the reply and reports an
error that mentions the review identifier.

## Capture a real request

The quickest way to get a realistic request is to log it from inside your service. Add a
line that writes the raw body to the log, then trigger the operation in a test cluster:

```shell
kubectl apply -f sample-object.yaml
kubectl logs deployment/my-webhook > captured.log
```

Extract the JSON body from the log and save it as `request.json`. Remove any data
that you do not want to keep, such as credentials in mounted objects.

## Replay the request

With the saved request you can call your service directly, without a cluster:

```shell
curl --cacert ca.crt \
  -H 'Content-Type: application/json' \
  --data @request.json \
  https://my-webhook.example.svc:8443/validate
```

Pipe the output through `jq` to make it readable:

```shell
curl --cacert ca.crt -H 'Content-Type: application/json' \
  --data @request.json https://my-webhook.example.svc:8443/validate | jq .
```

## Check the response automatically

A short script can compare the request and the response, so that you notice mistakes
early. The following example checks that the identifier is echoed correctly:

```shell
req_uid=$(jq -r '.request.uid' request.json)
resp_uid=$(curl -s --cacert ca.crt -H 'Content-Type: application/json' \
  --data @request.json https://my-webhook.example.svc:8443/validate | jq -r '.response.uid')

if [ "$req_uid" = "$resp_uid" ]; then
  echo "uid matches"
else
  echo "uid mismatch: $req_uid vs $resp_uid"
  exit 1
fi
```

Run the script as part of your continuous integration pipeline so that a regression in
the handler is caught before release.

## Test the failure paths

A webhook should be tested with inputs that cause it to reject or fail:

* An object that violates your policy, to confirm that `allowed` is `false` and that the
  `status.message` explains the reason.
* A malformed body, to confirm that your service returns an HTTP error rather than
  crashing.
* A request that takes longer than the configured timeout, to see how your
  `failurePolicy` setting behaves.

For each case, record the expected response and add it to your test suite.

## Check TLS configuration

Most failures in a first deployment come from certificates. Verify that:

* The certificate presented by the service contains the DNS name of the Service, in
  the form `<service>.<namespace>.svc`.
* The `caBundle` in the webhook configuration is the base64-encoded CA that signed the
  certificate.
* The service port in the configuration matches the port that the container listens on.

You can check the served certificate with `openssl`:

```shell
openssl s_client -connect my-webhook.example.svc:8443 -servername my-webhook.example.svc </dev/null 2>/dev/null \
  | openssl x509 -noout -subject -dates -ext subjectAltName
```

## Read the API server's view

If the service looks correct but the operation still fails, ask the API server what it
saw. Events and the error text returned by `kubectl` usually include the webhook name
and the reason, for example a timeout or a certificate error. On clusters where you can
read the control plane logs, search for the webhook name to see the exact failure.

## {{% heading "whatsnext" %}}

* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
* Learn about [versions in CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/).
