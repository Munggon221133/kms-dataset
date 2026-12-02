---
title: Mounting Configuration Objects
content_type: concept
weight: 36
---

<!-- overview -->
This page explains how Pods use ConfigMaps and Secrets as files. It covers
declaration, mounting, permissions and update behavior.

<!-- body -->
## Overview

A ConfigMap or Secret holds key-value data. When a Pod mounts it, every key is
presented to the container as a file, and the value is the content of that file.
This is the most common way to supply configuration files and credentials to
applications that read them from disk.

## Declaring the object in the Pod

Each ConfigMap you want to use needs to be referred to in `.spec.configSources`.
The entry gives the source a name, which containers use when they mount it.
Secrets follow the same rule, and each Secret you want to use needs to be referred
to in `.spec.configSources` as well.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mounted-config
spec:
  containers:
  - name: app
    image: redis
    volumeMounts:
    - name: settings
      mountPath: /etc/settings
      readOnly: true
  configSources:
  - name: settings
    configMap:
      name: app-settings
```

If several containers in the Pod need the same object, each container has its own
`volumeMounts` block, but only one `.spec.configSources` entry is needed per
object.

## Mounting

The `mountPath` is the directory where the files appear. Choose a directory that
the image does not already use, because the mount hides existing content. Set
`readOnly: true`, because the files are managed by the kubelet and should not be
edited by the application.

Each key in the `data` map becomes a file name under `mountPath`. Keys that are
not valid file names cannot be projected, so keep key names simple.

## Selecting keys

Use `items` to project a subset of the keys, and to rename them on disk:

```yaml
  configSources:
  - name: settings
    configMap:
      name: app-settings
      items:
      - key: log-level
        path: level.conf
```

Only the listed keys appear in the directory.

## File modes

The default file mode is `0644`. Credentials usually need a tighter mode.

```yaml
    secret:
      secretName: db-credentials
      defaultMode: 0400
```

For containers that run as a non-root user, set `fsGroup` in the Pod security
context so that the files are readable by the process.

## Update behavior

The kubelet checks mounted objects on a periodic sync and rewrites the files when
the source object differs. The delay is bounded by the sync period plus the cache
propagation time, so edits can take up to a minute or more to appear.

Applications must watch the files, or re-read them, to pick up the latest content.
Files mounted with `subPath` are not refreshed. Objects marked `immutable` never
change, and the kubelet does not watch them.

## Choosing between files and environment variables

| Method | Refreshes while running | Typical use |
|--------|-------------------------|-------------|
| Files | Yes, except with `subPath` | Config files, certificates |
| Environment variables | No | Simple flags and endpoints |

Prefer files when the data can change during the life of the Pod, or when the
value is sensitive and should not appear in process listings.

## Limits

A ConfigMap or Secret can hold at most 1 MiB of data. Split larger content across
objects, or use a different storage mechanism.

## Troubleshooting

* If a Pod stays in `ContainerCreating`, describe it and look for a mount error
  that names the missing object.
* If a directory is empty, check the key names under `items`.
* If a change does not show up, check for `subPath` and for `immutable`.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).
