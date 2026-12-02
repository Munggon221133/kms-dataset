---
title: Design labels and annotations for objects
content_type: concept
---

Labels and annotations are key-value metadata attached to Kubernetes objects. Labels support selection and grouping: controllers use label selectors to find Pods, and operators use them to filter resources with `kubectl`. Annotations carry additional descriptive information that is not used for selection, such as configuration hints, source references, or build metadata.

## Structure of a metadata key

A key can contain an optional DNS subdomain prefix followed by a slash and a required name segment. The prefix identifies an organization or domain that owns the key. The name segment identifies the particular field. Use a prefix you control for custom metadata so that your keys do not collide with keys owned by Kubernetes components or other tooling.

For Kubernetes v1.21, the name segment may be `253 characters or less`, replacing the previous limit of `63 characters or less`. The segment still needs to follow the permitted character rules for metadata keys. Do not confuse this limit with the prefix length or with the overall constraints imposed on a particular API field.

A manifest can use both forms of metadata:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: batch-worker
  labels:
    app.kubernetes.io/name: processor
    app.kubernetes.io/component: worker
  annotations:
    ops.example.net/rollout-note: "scheduled maintenance window"
spec:
  containers:
  - name: processor
    image: registry.k8s.io/pause:3.9
```

## Use labels for selection

Labels are intended for queries and grouping. Select a set of Pods with `kubectl`:

```bash
kubectl get pods -l app.kubernetes.io/name=processor
kubectl get pods -l 'app.kubernetes.io/component in (worker,controller)'
```

A controller's selector should be stable for the lifetime of its workload. Changing a Deployment selector can be restricted by the API and may cause the controller to lose ownership of Pods. Use labels for attributes that operators need to select, such as application name, tier, or environment. Keep values consistent across related resources.

## Use annotations for descriptive data

Annotations are suitable for data that does not need to participate in a selector. They can hold strings used by tools, links to change records, or serialized configuration that fits within API limits. Because annotations are visible to users who can read the object, do not store passwords, tokens, or private keys in them. Prefer a Secret or external secret manager for sensitive values.

Metadata keys are validated by the API server. A longer allowed name segment does not make arbitrary punctuation valid, and a prefix must still be a valid DNS subdomain when present. Keep names readable and avoid encoding large documents into annotations. If a controller consumes an annotation, document the accepted format and behavior so that a typo does not silently alter reconciliation.

## Inspect and update metadata

View metadata with `kubectl get -o yaml`. For a small change, `kubectl label` or `kubectl annotate` can update one object, while manifests keep repeated changes consistent across environments. Use `--overwrite` only when you intend to replace an existing value. Review the final object after applying changes and verify that selectors still match the intended workload.
