---
title: Configure Pods Using Secrets and ConfigMaps Together
content_type: task
weight: 58
---

<!-- overview -->

This page shows how to combine a Secret and a ConfigMap in a single Pod, so that
sensitive values and ordinary settings are both supplied to a container without
being baked into the image.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

<!-- steps -->

## Compatibility

Configuring Pods from ConfigMaps and Secrets this way is available in Kubernetes v1.3 and later.

## Create the objects

Create a ConfigMap holding a non-sensitive setting:

```shell
kubectl create configmap app-settings --from-literal=LOG_LEVEL=info
```

Create a Secret holding a sensitive value:

```shell
kubectl create secret generic app-credentials --from-literal=API_TOKEN=example-token-value
```

## Reference both in one Pod

The following Pod loads every key of the ConfigMap as an environment variable and
selects a single key from the Secret:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: combined-config
spec:
  containers:
  - name: app
    image: busybox:1.33
    command: ["sh", "-c", "env | sort; sleep 3600"]
    envFrom:
    - configMapRef:
        name: app-settings
    env:
    - name: API_TOKEN
      valueFrom:
        secretKeyRef:
          name: app-credentials
          key: API_TOKEN
```

Create the Pod:

```shell
kubectl apply -f combined-config.yaml
```

Verify the variables are present:

```shell
kubectl logs combined-config | grep -E 'LOG_LEVEL|API_TOKEN'
```

The output lists `LOG_LEVEL=info` and the Secret value for `API_TOKEN`.

## Key naming rules

Each key must be a valid environment variable name. A key that is not valid is
skipped, and the Pod emits an event naming the skipped key. You can inspect the
events with:

```shell
kubectl describe pod combined-config
```

## Handling name collisions

When the same name is defined by `env` and by `envFrom`, the value in `env`
takes precedence. When two `envFrom` sources define the same name, the last
source in the list takes precedence. Keep names distinct where you can, so the
resulting environment is easy to reason about.

## Optional references

By default, a Pod will not start if a referenced Secret or ConfigMap is missing.
To allow the Pod to start anyway, mark the reference as optional:

```yaml
envFrom:
- secretRef:
    name: maybe-present
    optional: true
```

## Volumes as an alternative

You can also project both objects into a single directory by using a `projected`
volume. This is useful when an application expects to read all of its
configuration from files under one path:

```yaml
volumes:
- name: all-config
  projected:
    sources:
    - configMap:
        name: app-settings
    - secret:
        name: app-credentials
```

Each key appears as a file under the mount path, and the file permissions can be
set with `defaultMode`.

## Cleaning up

```shell
kubectl delete pod combined-config
kubectl delete configmap app-settings
kubectl delete secret app-credentials
```

## {{% heading "whatsnext" %}}

* Read more about [Secrets](/docs/concepts/configuration/secret/).
* Read more about [ConfigMaps](/docs/concepts/configuration/configmap/).
