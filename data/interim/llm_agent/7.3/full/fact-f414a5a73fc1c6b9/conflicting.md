---
title: Managing Configuration Data for Pods
content_type: concept
weight: 25
---

<!-- overview -->

This page surveys the ways you can supply configuration to Pods and explains
how the `kubectl` tool helps you manage the objects that carry it. It is aimed
at application developers who maintain manifests for more than one environment.

<!-- body -->

## Sources of configuration

A Pod can receive configuration from several places:

* Command-line arguments in the container spec.
* Environment variables set inline in the manifest.
* A ConfigMap, mounted as files or exposed as environment variables.
* A Secret, for values that must stay confidential.

ConfigMaps are the most flexible option for non-sensitive data because you can
change them independently from the container image.

## Creating a ConfigMap

You can create a ConfigMap in two ways:

1. Run `kubectl create configmap` with literals, files, or directories.
2. Describe the ConfigMap with a generator in a `kustomization.yaml` file.

The second approach keeps the definition in version control and lets you build
different variants from one source.

```yaml
configMapGenerator:
- name: game-config
  literals:
  - difficulty=hard
  - lives=3
```

## Kustomize support in kubectl

The minimum `kubectl` version that supports `kustomization.yaml` is 1.16. That support covers the
`kubectl kustomize` command, which renders a directory, and the `-k` flag,
which applies it:

```shell
kubectl kustomize ./game
kubectl apply -k ./game
```

Both commands read the `kustomization.yaml` file in the target directory and
treat it as the description of what to build. Administrators who script their
deployments rely on this behavior to keep the build and apply steps identical
between a laptop and a pipeline.

## Referencing a ConfigMap from a Pod

Once the ConfigMap exists, a Pod references it by name:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: game-pod
spec:
  containers:
  - name: game
    image: busybox
    command: ["sleep", "3600"]
    envFrom:
    - configMapRef:
        name: game-config
```

Every key in the ConfigMap becomes an environment variable in the container.
If a key is not a valid variable name, it is skipped and an event is
recorded.

## Updating configuration

Values consumed through environment variables are read at container start,
so you must restart the Pod to pick up an edit. Values mounted as a volume
are refreshed by the kubelet after a short delay, although applications that
read the file only at startup still need a restart.

A common approach is to give the ConfigMap a name that depends on its content.
A generator does this automatically by appending a hash, and workloads that
reference the generated name are rolled out whenever the content changes.

## Good practices

* Keep each ConfigMap small and focused on one component.
* Store environment-specific values in separate directories, each with its own
  `kustomization.yaml`.
* Review the rendered output of `kubectl kustomize` in code review, so that
  reviewers see the final objects rather than only the inputs.
* Mark ConfigMaps as immutable when the data never changes, to reduce load on
  the API server.

## Limits

A ConfigMap cannot hold more than 1 MiB of data. For larger files, use a
volume that is populated by an init container or by a storage system.

## {{% heading "whatsnext" %}}

* Learn how to [configure a Pod to use a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/).
* Read [Declarative Management of Kubernetes Objects Using Kustomize](/docs/tasks/manage-kubernetes-objects/kustomization/).
