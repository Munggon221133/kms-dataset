---
title: Organizing ConfigMaps with Kustomize Overlays
content_type: task
weight: 30
---

<!-- overview -->

This page shows how to keep ConfigMap data for several environments in one
repository by layering overlays on top of a shared base. It builds on
[Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/)
and focuses on patterns that page does not cover.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You should already be comfortable creating a ConfigMap from literals and files.

<!-- steps -->

## Layout of a base and overlays

Create a directory structure like this:

```
app/
  base/
    kustomization.yaml
    app.properties
  overlays/
    staging/
      kustomization.yaml
    production/
      kustomization.yaml
```

The base holds the settings every environment shares. Each overlay refers to
the base and adds or replaces values.

## Define the base

Create `base/app.properties`:

```
log.level=info
cache.enabled=true
```

Create `base/kustomization.yaml`:

```yaml
configMapGenerator:
- name: app-config
  files:
  - app.properties
```

## Add an overlay

An overlay merges extra data into the generated ConfigMap. Create
`overlays/staging/kustomization.yaml`:

```yaml
resources:
- ../../base
configMapGenerator:
- name: app-config
  behavior: merge
  literals:
  - log.level=debug
```

The `behavior` field accepts three values:

* `create`: generate a ConfigMap (the default when the field is omitted).
* `replace`: replace the whole ConfigMap from the base.
* `merge`: add keys to the base ConfigMap and overwrite keys that already exist.

Without `behavior: merge` or `behavior: replace`, two generators with the same
name in one build cause an error.

## Preview the output

Render the result before you apply it:

```shell
kubectl kustomize overlays/staging
```

The command prints the generated manifests to standard output. Inspect the
name of the ConfigMap: kustomize appends a hash suffix that is derived from
the content, for example `app-config-8k2d9fh7tb`.

## Apply the overlay

```shell
kubectl apply -k overlays/staging
```

Because the name includes a content hash, editing a value produces a
ConfigMap with a different name. Kustomize rewrites every reference to it in
Pods and Deployments that are part of the same build, which triggers a rolling
update of the workloads that use it.

## Turn off the name suffix

If other tools expect a fixed name, disable the hash in the overlay:

```yaml
generatorOptions:
  disableNameSuffixHash: true
```

With the suffix disabled, changing a value does not restart Pods on its own.
You must restart the workload yourself, for example with
`kubectl rollout restart deployment/<name>`.

## Add labels and annotations to generated objects

`generatorOptions` can also attach labels and annotations to every generated
ConfigMap:

```yaml
generatorOptions:
  labels:
    environment: staging
  annotations:
    owner: platform-team
```

## Clean up

```shell
kubectl delete -k overlays/staging
```

This removes every object that the overlay produced, including the generated
ConfigMap.

## {{% heading "whatsnext" %}}

* Read [Declarative Management of Kubernetes Objects Using Kustomize](/docs/tasks/manage-kubernetes-objects/kustomization/).
* Learn how to [use a ConfigMap in a volume](/docs/tasks/configure-pod-container/configure-pod-configmap/).
