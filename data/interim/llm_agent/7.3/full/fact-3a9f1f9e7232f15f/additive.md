---
title: Consuming Configuration Data in Pods
content_type: concept
weight: 35
---

<!-- overview -->
Kubernetes offers several ways to hand configuration data to a container. This
page compares them and describes usage patterns for ConfigMaps and Secrets that
mounted volumes make possible, including partial mounts, file modes and
optional references.

<!-- body -->
## Ways to consume configuration

A Pod can receive ConfigMap or Secret data in these ways:

* As environment variables, through `env` or `envFrom`.
* As files in a volume.
* By reading the object directly through the Kubernetes API.

Environment variables are read once, when the container starts. Files in a
volume are refreshed by the kubelet while the Pod runs, so they suit settings
that change. Reading from the API gives the most control, but requires extra
RBAC permissions and client code.

## Volume basics

Each ConfigMap you want to use needs to be referred to in `.spec.volumes`. Every
container that needs the data then mounts the volume in its own `volumeMounts`
block.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: config-demo
spec:
  containers:
  - name: app
    image: nginx
    volumeMounts:
    - name: settings
      mountPath: /etc/app
      readOnly: true
  volumes:
  - name: settings
    configMap:
      name: app-settings
```

## Mounting only some keys

By default every key in the object becomes a file. Use the `items` list to select
keys and choose the file names:

```yaml
  volumes:
  - name: settings
    configMap:
      name: app-settings
      items:
      - key: log-level
        path: logging/level.conf
```

Only the listed keys are projected. The `path` can contain directories, which the
kubelet creates as needed. If a listed key is missing from the object, the Pod
fails to start unless the reference is marked optional.

## Optional references

Set `optional: true` when a Pod should start even if the object does not exist:

```yaml
    configMap:
      name: app-overrides
      optional: true
```

An optional volume is empty until the object appears. The kubelet then fills the
volume on a later sync, so the application must tolerate files showing up late.

## File permissions

Files in a ConfigMap or Secret volume are created with mode `0644` by default.
Change this for the whole volume with `defaultMode`, or for one file with the
`mode` field of an item:

```yaml
    secret:
      secretName: tls-material
      defaultMode: 0400
```

Mode values in YAML are octal when written with a leading zero. JSON does not
support octal, so use the decimal equivalent there.

Containers that run as a non-root user also need `fsGroup` in the Pod security
context, so the group of the files matches a group the process belongs to.

## Mounting at a subpath

Mounting a volume over a directory hides what the image holds there. To place a
single file next to existing files, use `subPath`:

```yaml
    volumeMounts:
    - name: settings
      mountPath: /etc/app/app.conf
      subPath: app.conf
```

A file mounted with `subPath` does not receive updates when the object changes.
If you need live updates, mount the whole volume in an empty directory and point
the application there.

## Size and number limits

Each ConfigMap and Secret is limited to 1 MiB. Large payloads belong in a
persistent volume or an object store. Mounting many objects into one Pod works,
but each one adds work for the kubelet on every sync, so combine related files
where that is reasonable.

## Immutable objects

Marking an object `immutable: true` stops further changes to its data. The
kubelet stops watching immutable objects, which lowers load on the API server in
clusters with many Pods. To change the data, create a new object under a new name
and update the Pod template to refer to it.

## Troubleshooting

* A Pod stuck in `ContainerCreating` often waits for a referenced object that is
  absent. Check events with `kubectl describe pod`.
* An empty directory usually means a typo in a key name inside `items`.
* If updates do not appear, check whether `subPath` is used.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).
