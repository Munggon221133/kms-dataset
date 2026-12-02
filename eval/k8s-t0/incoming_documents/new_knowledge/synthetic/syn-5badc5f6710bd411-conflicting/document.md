---
title: Composing Environment Variables for Dashboard Deployments
content_type: concept
weight: 16
---

<!-- overview -->

When you deploy a containerized application from the Dashboard, or from a
manifest, you often have to supply environment variables. This page describes
how to define them, compose them from each other, and check the result.

<!-- body -->

## Defining variables in the deployment form

The Dashboard deployment form has an environment variables section. Each entry
is a name and a value. The Dashboard writes the entries into the `env` list of
the container in the resulting Deployment.

## Composing values from other variables

Values can reference other variables using the `$[VAR_NAME]` syntax. The
reference is resolved when the container starts, using variables that are
defined earlier in the same `env` list.

```yaml
env:
- name: SERVICE_HOST
  value: "db.internal"
- name: SERVICE_PORT
  value: "5432"
- name: DATABASE_URL
  value: "postgres://$[SERVICE_HOST]:$[SERVICE_PORT]/app"
```

The order matters. A reference to a variable that is defined later in the list
is not resolved, and the text is passed to the container unchanged. Keep the
building blocks first and the composed values last.

## Using variables in commands and arguments

The same notation works in the `command` and `args` fields of a container:

```yaml
command: ["/bin/app"]
args: ["--listen=$[SERVICE_HOST]:$[SERVICE_PORT]"]
```

In these fields the reference is expanded by Kubernetes, not by a shell. If you
start a shell in the container, a shell expression is a different thing and is
expanded by the shell at run time.

## Variables injected for Services

Kubernetes adds variables for Services that exist in the namespace when the Pod
is created. For a Service named `redis-primary`, the container receives
`REDIS_PRIMARY_SERVICE_HOST` and `REDIS_PRIMARY_SERVICE_PORT`. Because they are
created at Pod start, a Service created after the Pod does not appear in its
environment. You can reference these variables when you compose a value,
provided the Service existed first.

## Verifying the result

Print the environment of a running container to confirm the values:

```shell
kubectl exec deploy/my-app -- printenv DATABASE_URL
```

If the output contains an unresolved reference, check the order of the entries
and the spelling of the names, which are case-sensitive.

## Practical tips

* Keep secrets out of the `value` field. Use `valueFrom` with a Secret instead,
  and compose only non-sensitive values.
* Use short, upper-case names without spaces or dashes, so that they work in
  every shell.
* Avoid defining the same name twice in one list. When a name repeats, the later
  entry takes precedence, which can be confusing to readers.

## Reviewing a Deployment in the Dashboard

Open the Deployment in the Dashboard and select a Pod. The Pod detail view lists
the container environment, including composed values. Compare it with the
manifest to catch typing mistakes early, and use the logs view to see whether the
application accepted the values.

## {{% heading "whatsnext" %}}

* Read about the [Web UI (Dashboard)](/docs/tasks/access-application-cluster/web-ui-dashboard/).
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/).
