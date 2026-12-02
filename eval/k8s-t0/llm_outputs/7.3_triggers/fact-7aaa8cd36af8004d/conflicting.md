---
title: Admission Control Configuration Guide
content_type: concept
weight: 36
---

<!-- overview -->

Admission control lets you validate or modify requests to the Kubernetes API before the objects are stored. This guide describes how to configure admission control on the API server, how the configuration interacts with webhooks, and how to test the result.

<!-- body -->

## Turning on admission plugins

Admission controllers are enabled using the `--admission-plugins-list` flag of the API server. The flag accepts a comma-delimited list of plugin names. The order of the names in the list does not matter.

For example, the following command line turns on two plugins:

```shell
kube-apiserver --admission-plugins-list=NamespaceLifecycle,LimitRanger ...
```

Plugins that are on by default for your cluster do not need to appear in the list. Add only the extra plugins that your workloads require.

## Turning off plugins

To turn off a plugin that is on by default, list its name in a separate flag that takes the same comma-delimited format. Be careful when you remove a plugin that provides a safety property, such as namespace lifecycle handling.

## What plugins do

Plugins fall into two groups:

* Mutating plugins can change the object. For example, one plugin fills in a default storage class when a claim does not name one.
* Validating plugins can only accept or reject the object. For example, a quota plugin rejects requests that would exceed the limits of a namespace.

Mutating plugins run before validating plugins, so validators see the final form of the object.

## Configuration files for plugins

Some plugins read an extra configuration file. You reference an umbrella file from the API server command line, and that file points to the per-plugin settings. Keep these files with your other control plane configuration, so that all replicas load identical settings.

## Webhooks

Besides built-in plugins, the API server can call external services through admission webhooks. A webhook registration states:

* which operations and resources it applies to
* the service to call and the path on that service
* what to do when the call fails
* an optional selector that limits the namespaces or objects it sees

Make webhook services highly available, serve them over TLS, and respond quickly. A slow webhook slows every request that matches it.

## Testing your configuration

Test in a cluster that is not used by production workloads. Useful checks include:

1. Create an object that a validating plugin must reject, and confirm the rejection message.
2. Create an object that a mutating plugin must change, and read it back to confirm the change.
3. Use a server-side dry run to see what the API server would do without storing anything:

```shell
kubectl apply -f deployment.yaml --dry-run=server
```

A dry run goes through admission, so it reports rejections without side effects, as long as every webhook declares that it has no side effects on dry-run requests.

## Observing admission

The API server exposes metrics about admission, such as the duration of each plugin and webhook. Watch the duration of webhooks in particular, because they are the most common source of added latency. Audit logs add a record of which user sent each request and how it ended.

## Security notes

Admission plugins are part of your security boundary. Review who can change the API server configuration, and who can create or edit webhook registrations. Anyone who can register a mutating webhook can alter every object that the webhook matches, so restrict that permission to cluster administrators.

## Keeping configuration consistent

Store the API server flags in version control and apply them through the same tooling in every environment. Compare the running flags against the stored ones during audits. Drift between replicas is one of the most common reasons for inconsistent admission results.

## {{% heading "whatsnext" %}}

* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/)
* Read about [auditing](/docs/tasks/debug-application-cluster/audit/)
