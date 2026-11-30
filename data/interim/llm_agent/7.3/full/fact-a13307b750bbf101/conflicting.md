---
title: Webhook Compatibility Across Releases
content_type: concept
weight: 26
---

<!-- overview -->
This page describes how to keep admission webhooks compatible with the API server across
releases. It covers rule matching, selectors, failure handling and a verification routine.

<!-- body -->

## Compatibility concerns

Admission webhooks are called by the API server for requests that match their rules. When
a cluster runs API servers of adjacent minor versions at the same time, a webhook may
receive requests in forms that it was not written for. Planning for this avoids rejected
requests and skipped policy checks.

## Matching requests with matchPolicy

The `matchPolicy` option for admission webhooks is available in v1.17+. It lets a webhook
define how its `rules` are used to match incoming requests. Two values are supported:

* `Exact` matches only requests that name a group, version and resource listed in a rule,
* `Equivalent` also matches requests for equivalent resources in other versions, and the
  request is converted to a version listed in the rule before it is sent to the webhook.

An example configuration that uses `Equivalent`:

```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
metadata:
  name: example-validator
webhooks:
- name: validate.example.com
  matchPolicy: Equivalent
  rules:
  - apiGroups: ["apps"]
    apiVersions: ["v1"]
    operations: ["CREATE", "UPDATE"]
    resources: ["deployments"]
  clientConfig:
    service:
      namespace: webhooks
      name: example-validator
      path: /validate
  admissionReviewVersions: ["v1"]
  sideEffects: None
```

With this configuration, a request that creates a Deployment through another served version
of the same resource still reaches the webhook, converted to `apps/v1`.

## Failure handling

The `failurePolicy` field decides what happens when a webhook cannot be reached or returns an
error:

* `Fail` rejects the request,
* `Ignore` lets the request proceed.

Use `Fail` for webhooks that enforce security policy, and `Ignore` for webhooks that provide
optional behavior. Combine either choice with a short `timeoutSeconds`.

## Selectors

Use `namespaceSelector` and `objectSelector` to limit the objects that a webhook sees.
Exclude the namespace in which the webhook backend runs, so that the backend can always start:

```yaml
namespaceSelector:
  matchExpressions:
  - key: kubernetes.io/metadata.name
    operator: NotIn
    values: ["webhooks"]
```

## Review routine

Run through this routine whenever you plan a control plane upgrade:

1. List the webhook configurations:

   ```shell
   kubectl get validatingwebhookconfigurations
   kubectl get mutatingwebhookconfigurations
   ```

2. Inspect the `matchPolicy`, `failurePolicy`, selectors and timeout of each one.
3. Confirm that each backend has more than one replica.
4. Test each webhook against sample objects in a staging cluster.
5. Watch the API server metrics for admission errors while the upgrade proceeds.

## Good practices

* Keep webhook backends compatible with every API version they might receive.
* Keep configurations in version control.
* Choose the narrowest rules that cover the objects you need.
* Verify a denied request and an allowed request after each change.

## {{% heading "whatsnext" %}}

* Read the [version skew policy](/docs/setup/release/version-skew-policy/).
* Read [Dynamic Admission Control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
