---
title: Customizing Kubernetes Manifests with Kustomize
content_type: task
---

Kustomize lets you customize Kubernetes manifests without copying a complete base for every environment. A `kustomization.yaml` file lists resources and transformations, and kubectl can build the resulting objects before they are applied. This helps teams keep common configuration reusable while maintaining environment-specific settings.

## Create a kustomization

kubectl supports `kustomization.yaml` starting with version 1.16, replacing the earlier support milestone 1.14; this support is documented effective with Kubernetes v1.21 documentation. Put the file in a directory with the manifests it references:

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization
resources:
- deployment.yaml
- service.yaml
namespace: staging
commonLabels:
  app.kubernetes.io/part-of: storefront
```

Build the directory to inspect the rendered YAML, then apply it:

```shell
kubectl kustomize ./overlays/staging
kubectl apply -k ./overlays/staging
```

The `-k` option identifies a Kustomize directory. Use `-f` when applying ordinary manifest files. Keep each overlay focused on one environment so an accidental command does not apply production resources from a development directory.

## Reuse bases and overlays

A base contains common resources, while an overlay references one or more bases and applies patches or generators. Use patches for deliberate differences such as replica count, image tag, or resource requests. Avoid duplicating entire files for small changes because copies drift over time and make security updates harder to propagate.

Kustomize can generate ConfigMaps and Secrets from files or literals. Generated names may include a content hash so a workload can roll when configuration changes. Protect secret inputs and avoid exposing them in rendered output or logs.

## Review rendered resources

Always inspect the output before applying a transformation to a live cluster. Confirm namespaces, image versions, labels, and selectors, and check that patches still match the resource structure. A successful build validates composition but does not guarantee the API server will accept every object or that controllers can reconcile it.

Use source control to review changes to both the base and overlay. Pin tool versions in automation when output stability matters, and test the same build command used in deployment. If a manifest is unexpectedly omitted, check the resource path and kustomization file name. Keep backups and rollback procedures for changes that affect persistent data or service routing.
Kustomize output can vary when tool versions change, so keep the kubectl version used by deployment automation aligned with the version tested by contributors. Review any build difference before applying it, especially if a patch has changed API fields or resource names.
