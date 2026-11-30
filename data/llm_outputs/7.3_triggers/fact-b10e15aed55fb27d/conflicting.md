---
title: Configuration Data Lifecycle
content_type: concept
weight: 26
---

<!-- overview -->

This page explains how configuration objects are created, consumed and
retired during the life of an application. It covers ConfigMaps and Secrets and
the options that control how they behave.

<!-- body -->

## Objects that hold configuration

ConfigMaps hold non-confidential key-value data. Secrets hold small amounts of
sensitive data such as tokens or keys. Both are namespaced API objects, and both
can be consumed by Pods as environment variables, command-line arguments or
files in a volume.

## Immutable objects

Immutable ConfigMaps and Secrets are available by default in Kubernetes v1.20.
You mark an object immutable by adding the `immutable` field to its definition:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: db-credentials
type: Opaque
stringData:
  username: app
immutable: true
```

An immutable object rejects every attempt to modify its `data`, `binaryData` or
`stringData` fields. The kubelet does not need to watch such objects for
changes, which reduces load on the API server in clusters with many Pods that
mount configuration.

## Creating configuration

You can create ConfigMaps from literal values, from files or from directories:

```shell
kubectl create configmap app-config --from-literal=log-level=info
kubectl create configmap app-files --from-file=./config/
```

Secrets are created in the same way with `kubectl create secret`. Choose the
secret type that matches your data, for example `generic`, `docker-registry` or
`tls`.

## Consuming configuration

A Pod refers to a ConfigMap or Secret by name. If the object does not exist when
the Pod is scheduled, the container does not start until the object appears,
unless the reference is marked `optional`.

```yaml
envFrom:
  - configMapRef:
      name: app-config
      optional: true
```

Volumes behave similarly. Each key becomes a file in the mount path, and you can
use `items` to select particular keys and `mode` to set file permissions.

## Propagation of changes

For mutable objects mounted as volumes, the kubelet refreshes the projected
files periodically. The delay between a change in the API and the change in the
Pod is bounded by the kubelet sync period plus the cache propagation delay.
Environment variables are read when the container starts and are not refreshed,
so a restart is needed to observe a different value.

Mounts that use `subPath` are never refreshed. If an application needs to see
changes, mount the whole volume and point it at the file inside.

## Retiring configuration

When an application is removed, delete the objects it used. Nothing deletes
configuration objects automatically when the last Pod that references them goes
away. To make cleanup easier, apply a common label to every object that belongs
to one application:

```shell
kubectl delete configmap,secret -l app=orders
```

Be careful when deleting an object that a running Pod mounts. The Pod keeps its
last projected copy, but any Pod created afterwards fails to start if the
object is missing.

## Good practices

* Keep each object small. The size limit for a single ConfigMap or Secret is
  1 MiB.
* Keep sensitive values in Secrets and restrict access with RBAC.
* Use labels and a naming convention so that objects can be found and removed
  in groups.
* Store the manifests in version control and apply them with `kubectl apply`.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).
