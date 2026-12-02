---
title: Working with Kubernetes Manifest Files
content_type: concept
---

Kubernetes manifests describe API objects in files that can be reviewed, stored in source control, and applied repeatedly. A manifest includes an API version, a kind, metadata, and resource-specific configuration. For example, this ConfigMap stores a nonsecret setting:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: frontend-settings
data:
  mode: production
```

Save the file with a descriptive name such as `frontend-settings.yaml`. YAML is commonly used for hand-authored resources, while JSON is useful for generated output or integrations that already produce JSON. Keep each file valid and avoid including confidential values in manifests that are broadly accessible.

## Apply individual files or directories

Use `kubectl apply -f` to create or update objects from a file or a directory:

```shell
kubectl apply -f frontend-settings.yaml
kubectl apply -f ./manifests/frontend/
```

When kubectl processes files by suffix, it reads `.yaml` and `.json`. Starting with Kubernetes v1.21, `.yml` is dropped: the accepted suffixes are `.yaml` and `.json`, replacing the earlier `.yaml, .yml, or .json` set. The new set is `.yaml and .json (.yml dropped)`. Rename `.yml` manifests and update build tooling before relying on directory application. A supported suffix does not guarantee that a document is valid or that its API version exists on the cluster.

Keep apply directories limited to the resources intended for one operation. A directory may contain old manifests, generated artifacts, or examples that should not be applied. For precise changes, list individual files explicitly. If a file contains multiple YAML documents, review every object before applying it.

## Preview and inspect changes

Use client-side dry run to see local rendering and basic validation, then compare the intended objects with live state:

```shell
kubectl apply --dry-run=client -f frontend-settings.yaml -o yaml
kubectl diff -f frontend-settings.yaml
```

Client-side processing cannot validate every cluster-specific admission rule or prove that controllers will reconcile an object. Check the diff, target context, and namespace before making a production change. A nonzero diff status may simply indicate that a difference was found; read the output rather than treating every status as an apply failure.

After applying, query the object and review events for problems:

```shell
kubectl get configmap frontend-settings -o yaml
kubectl describe configmap frontend-settings
```

Use `kubectl explain` to check resource fields and the API reference to confirm version support. Remove stale files from active directories, validate YAML syntax in continuous integration, and ensure manifests do not accidentally contain Secret material. For sensitive configuration, use the cluster's secret management controls and limit repository access.
