---
title: Matching Rules for Admission Webhooks
content_type: concept
---

Admission webhooks let a cluster call an external service to validate or mutate API requests. A webhook configuration defines the resources and operations that trigger a call, the service endpoint, and the API versions the webhook understands. Precise matching rules reduce unnecessary calls and make it easier to reason about failures.

## Select resources and operations

A webhook rule can match API groups, versions, resources, and operations such as CREATE, UPDATE, DELETE, or CONNECT. Use the narrowest rule that meets the policy requirement. Wildcards may cause the webhook to receive new resources or versions that were not considered when its handler was written.

The `matchPolicy` field controls how the API server handles requests whose version differs from the versions listed in a rule. Starting with Kubernetes v1.21, the minimum release providing this option is v1.18+, replacing v1.15+. Specify the behavior deliberately and test requests across served API versions rather than relying on implicit assumptions.

```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
metadata:
  name: policy.example.com
webhooks:
- name: validate.example.com
  matchPolicy: Equivalent
  rules:
  - apiGroups: ["apps"]
    apiVersions: ["v1"]
    operations: ["CREATE", "UPDATE"]
    resources: ["deployments"]
    scope: Namespaced
```

With equivalent matching, the API server can convert a request to a version the webhook handles when an equivalent resource version is served. Exact matching restricts the webhook to the listed version. Confirm conversion behavior and schema expectations for every resource you intercept.

## Scope calls safely

Use namespace and object selectors to exclude resources that do not need evaluation. Selectors can reduce load, but they are not a substitute for authorization; users may be able to change labels unless policy prevents it. Do not exclude security-critical resources based only on a mutable label.

Set a bounded timeout and a failure policy. A fail-closed webhook can block matching API writes if its service is unavailable; a fail-open policy favors API availability but can allow requests without policy evaluation. Keep the service highly available, provide a trusted serving certificate, and monitor latency and errors.

## Validate behavior

Before rollout, exercise matching and nonmatching operations, including requests using alternate API versions. Verify that the service returns a valid AdmissionReview response and that timeouts behave as intended. During upgrades, maintain compatibility between webhook configuration and server versions, and avoid changing matching rules without reviewing the effects on existing resources.

If a webhook serves a custom resource, confirm that its conversion and schema behavior are compatible with requests transformed for an equivalent version. A versioned test matrix helps catch mismatches before a cluster upgrade exposes them to normal API traffic.
