---
title: Combine ConfigMaps and Secrets in Container Environment Variables
content_type: task
weight: 80
---

<!-- overview -->
This page shows patterns for supplying configuration to a container through
environment variables when the data comes from more than one source, and
explains the rules that decide which value a container receives.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should already know how to create a ConfigMap and a Secret. See
[Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
and [Secrets](/docs/concepts/configuration/secret/).

<!-- steps -->

## Create the example objects

Create a ConfigMap and a Secret with some overlapping and some distinct keys:

```shell
kubectl create configmap app-settings --from-literal=LOG_LEVEL=info --from-literal=REGION=east
kubectl create secret generic app-credentials --from-literal=DB_USER=reader --from-literal=REGION=secret-east
```

Note that both objects contain a key called `REGION`. This is on purpose and is
used below to show the precedence rules.

## Load several sources into one container

Use `envFrom` to define all of the data of an object as container environment
variables. The `envFrom` field is a list, so you can name several sources in the
same container:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: multi-source-pod
spec:
  containers:
  - name: demo
    image: busybox
    command: ["sh", "-c", "env | sort"]
    envFrom:
    - configMapRef:
        name: app-settings
    - secretRef:
        name: app-credentials
  restartPolicy: Never
```

When the Pod runs, its log lists `LOG_LEVEL`, `DB_USER` and `REGION`.

## Understand the precedence rules

When the same name is defined more than once, the container receives only one
value. The rules are:

1. A variable that is set in the `env` list of the container wins over any
   variable that comes from `envFrom`.
2. When two entries of the `envFrom` list contain the same key, the entry that
   appears later in the list wins.

In the example above, `REGION` is present in both objects. The Secret is listed
last, so the container sees `secret-east`. Reverse the order of the two entries
and the container sees `east`.

To make a choice explicit, define the variable by hand:

```yaml
    env:
    - name: REGION
      valueFrom:
        configMapKeyRef:
          name: app-settings
          key: REGION
```

## Add a prefix to avoid collisions

Each `envFrom` entry accepts a `prefix` field. The prefix is added in front of
every key from that source:

```yaml
    envFrom:
    - prefix: CFG_
      configMapRef:
        name: app-settings
    - prefix: SEC_
      secretRef:
        name: app-credentials
```

With these settings the container receives `CFG_REGION` and `SEC_REGION` as two
separate variables, and no value is hidden.

## Make a source optional

By default, a Pod that refers to an object that does not exist fails to start.
Set `optional: true` on the reference to let the Pod start without it:

```yaml
    envFrom:
    - configMapRef:
        name: maybe-present
        optional: true
```

If the object is created later, the running container does not see its data.
Environment variables are read when the container starts.

## Changes are not propagated

Environment variables are fixed for the lifetime of a container. If you edit a
ConfigMap or a Secret, restart the Pods that use it to apply the change. For
Deployments, a rollout restart does this:

```shell
kubectl rollout restart deployment/my-app
```

If you need values to refresh without a restart, mount the object as a volume
instead.

## Clean up

```shell
kubectl delete pod multi-source-pod
kubectl delete configmap app-settings
kubectl delete secret app-credentials
```

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/)
* Read about [Secrets](/docs/concepts/configuration/secret/)
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/)
