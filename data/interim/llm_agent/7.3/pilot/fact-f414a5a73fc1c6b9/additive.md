---
title: Composing Configuration with Kustomize Generators
content_type: task
weight: 35
---

<!-- overview -->

Kustomize lets you build ConfigMaps and Secrets from files and literals and
keep all related settings in one directory. This page shows how to organize such
a directory and how to use some options of the generators that are not covered
in the other ConfigMap tasks.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a working `kubectl`. `kubectl` supports `kustomization.yaml` since 1.14,
so check your client version with `kubectl version --client`.

<!-- steps -->

## Lay out the directory

Create a directory that holds the files and the `kustomization.yaml`:

```shell
mkdir app-config
cd app-config
printf 'log_level=info\nretries=3\n' > app.properties
printf 'ui.theme=dark\n' > ui.properties
```

## Generate a ConfigMap from several sources

A single generator entry can combine files and literal values:

```yaml
configMapGenerator:
- name: app-settings
  files:
  - app.properties
  - ui.properties
  literals:
  - region=eu-west
```

Render the result without applying it:

```shell
kubectl kustomize .
```

Each file becomes a key in the ConfigMap, and the file name is the key.
Literals become keys with the given values.

## Rename the key of a file

To store a file under a key other than its name, put the key before the path:

```yaml
configMapGenerator:
- name: app-settings
  files:
  - settings.ini=app.properties
```

This is useful when an application expects a fixed file name in the mounted
volume while you keep descriptive names in the directory.

## Generate from an env file

For files with one `KEY=value` entry per line, use `envs`. Each line becomes a
separate key, which suits applications that read environment variables:

```yaml
configMapGenerator:
- name: app-env
  envs:
  - app.properties
```

## Content hash suffixes

By default, a generated ConfigMap receives a name with a suffix that is derived
from its content. References to the ConfigMap from Pod templates in the same
kustomization are rewritten to the suffixed name. Editing the data therefore
produces a ConfigMap with a different name, and the Deployment rolls out the
Pods again.

You can turn the suffix off for a ConfigMap that other systems reference by a
fixed name:

```yaml
generatorOptions:
  disableNameSuffixHash: true
```

If you disable the suffix, a change to the data does not trigger a rollout by
itself. Restart the workload yourself after the change.

## Add labels and annotations

`generatorOptions` also lets you attach labels and annotations to every
generated object:

```yaml
generatorOptions:
  labels:
    team: payments
  annotations:
    owner-contact: platform-team
```

## Apply and verify

```shell
kubectl apply -k .
kubectl get configmaps -l team=payments
kubectl describe configmap -l team=payments
```

## Clean up

```shell
kubectl delete -k .
```

## {{% heading "whatsnext" %}}

- Read [Configure a Pod to Use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/).
- See [Declarative Management of Kubernetes Objects Using Kustomize](/docs/tasks/manage-kubernetes-objects/kustomization/).
