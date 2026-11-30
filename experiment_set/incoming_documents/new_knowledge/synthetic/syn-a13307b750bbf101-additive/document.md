---
title: Preparing Admission Webhooks for Control Plane Upgrades
content_type: concept
weight: 25
---

<!-- overview -->
Admission webhooks run in the request path of the API server, so they have to keep working
while the control plane is upgraded. This page describes a checklist for preparing webhooks
before an upgrade and for verifying them afterwards. It complements the
[version skew policy](/docs/setup/release/version-skew-policy/).

<!-- body -->

## Why webhooks matter during upgrades

During an upgrade of a high-availability control plane, API server instances at two
adjacent minor versions can run at the same time. A webhook may receive requests from either
instance. If a webhook cannot handle a request that it receives, the result depends on the
`failurePolicy` of its configuration:

* `Fail` rejects the API request,
* `Ignore` lets the request through without the webhook's decision.

Because of this, an unprepared webhook can either block operations or silently skip a policy
check during the upgrade window.

## Review how rules match requests

A webhook configuration lists `rules`, each with API groups, API versions and resources.
By default, a rule is matched against the version in which the request was made. The
`matchPolicy` field lets a webhook choose how its rules are used:

* `Exact` matches only requests that use a group, version and resource listed in the rule,
* `Equivalent` also matches requests for equivalent resources in other versions, and the
  request is converted to a version the webhook has listed before it is sent.

Choose `Equivalent` for webhooks that should apply to a resource no matter which version
a client uses. The webhook then does not need a new rule every time a version of the
resource is added.

## Pre-upgrade checklist

Before you upgrade the control plane, work through these items:

1. List all webhook configurations in the cluster:

   ```shell
   kubectl get validatingwebhookconfigurations
   kubectl get mutatingwebhookconfigurations
   ```

2. For each configuration, check the `matchPolicy`, `failurePolicy` and `timeoutSeconds`
   settings:

   ```shell
   kubectl get validatingwebhookconfigurations <name> -o yaml
   ```

3. Confirm that each webhook backend runs more than one replica, so that a Pod restart
   does not cause the API server to wait on a timeout.
4. Confirm that the webhook handles every `admissionReviewVersions` value that
   it declares.
5. Test the webhook against sample objects in a staging cluster.

## Limiting the blast radius

Use selectors to keep a webhook away from objects it does not need to see. In
particular, exclude the namespace that holds the webhook itself, and the system namespaces,
to avoid a situation where the webhook cannot start because it is waiting for its own approval.

```yaml
namespaceSelector:
  matchExpressions:
  - key: admission-webhook/skip
    operator: NotIn
    values: ["true"]
```

Label the namespaces that must be excluded with `admission-webhook/skip=true`.

## Monitoring during the upgrade

Watch these signals while the control plane is being upgraded:

* the rate of admission webhook failures reported by the API server metrics,
* the latency of calls to each webhook,
* the number of API requests rejected with an admission error,
* the logs of the webhook backends.

A rise in rejected requests during the upgrade is a sign that a webhook does not understand a
request that one of the API servers sends.

## Verifying after the upgrade

When all control plane instances are at the same version:

* create, update and delete a test object that each webhook should handle,
* confirm that the expected mutations were applied,
* confirm that a request that should be denied is still denied,
* review the logs for conversion or decoding errors.

## Good practices

* Keep webhook backends at least as capable as the oldest and the newest API server in use.
* Set a short `timeoutSeconds` so that a failing webhook does not stall requests for long.
* Store webhook configurations in version control and review them when planning an upgrade.

## {{% heading "whatsnext" %}}

* Read the [version skew policy](/docs/setup/release/version-skew-policy/).
* Read [Dynamic Admission Control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
